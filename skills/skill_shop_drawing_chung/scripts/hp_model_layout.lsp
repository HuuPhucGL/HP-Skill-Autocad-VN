;===============================================================================
; TEN FILE : hp_model_layout.lsp
; CONG DUNG: Trinh bay ho so bang CA Model va Layout tu cung mot hinh ve 1:1.
;            Moi to co 1 "vung in" A3 trong Model (khung KHONG in ra giay, layer
;            DefPoints, KHONG phai khung ten). Vung khung ten de trong.
; LENH     :
;   HPVUNG     - Dat vung in A3 trong Model: so to, ty le, diem goc duoi trai.
;   HPVUNGLAY  - Sinh Layout tu cac vung in, moi Layout 1 khung nhin khoa ty le.
;                Layout trung ten da co san thi bo qua, khong sua.
;   HPVUNGIN   - In moi vung in trong Model ra PDF A3 dung ty le.
; HAM LOI  : (HP:VUNG so tyle diem)  (HP:VUNGLAY)  (HP:VUNGIN thuMuc)
; CACH DUNG: APPLOAD -> nap file nay -> HPVUNG tung to -> HPVUNGLAY / HPVUNGIN.
;            Hinh khac ty le cua cung mot to: dat them vung in cung so to.
;            Kiem chu, kich thuoc Annotative da co dung ty le cua vung in.
; NGAY VIET: 23/12/2026
;===============================================================================

(defun _hpv-tim (n / x co)           ; ty le 1:n da co trong danh sach ty le chua
  (foreach x (dictsearch (namedobjdict) "ACAD_SCALELIST")
    (if (and (= (car x) 350) (= (cdr (assoc 300 (entget (cdr x)))) n)) (setq co T)))
  co)

(defun _hpv-tyle (n / s)             ; dat ty le chu thich, chua co thi them
  (setq s (strcat "1:" (itoa n)))
  (if (not (_hpv-tim s)) (command "_.-SCALELISTEDIT" "_A" s s "_E"))
  (setvar "CANNOSCALE" s))

;  Ten cac Layout dang co (viet hoa); khong dung layoutlist vi ban chay ngam khong co
(defun _hpv-layout ( / x r)
  (foreach x (dictsearch (namedobjdict) "ACAD_LAYOUT")
    (if (= (car x) 3) (setq r (cons (strcase (cdr x)) r))))
  r)

; Danh sach vung in: (so tyle xmin ymin), xep theo so to, ty le lon truoc
(defun _hpv-ds ( / ss i ed xd ds p x y)
  (if (setq ss (ssget "_X" '((0 . "LWPOLYLINE") (410 . "Model") (-3 ("HP_TO")))))
    (repeat (setq i (sslength ss))
      (setq ed (entget (ssname ss (setq i (1- i))) '("HP_TO"))
            xd (cdr (cadr (assoc -3 ed))) x nil y nil)
      (foreach p ed
        (if (= (car p) 10)
          (setq x (if x (min x (cadr p)) (cadr p)) y (if y (min y (caddr p)) (caddr p)))))
      (setq ds (cons (list (cdr (nth 0 xd)) (cdr (assoc 1070 xd)) x y) ds))))
  (vl-sort ds '(lambda (a b) (if (= (car a) (car b)) (> (cadr a) (cadr b)) (< (car a) (car b))))))

(defun _hpv-pt (x y) (strcat (rtos x 2 3) "," (rtos y 2 3)))

(defun HP:VUNG (so n p / x y)
  (setq x (car p) y (cadr p))
  (regapp "HP_TO")
  (entmake (list '(0 . "LWPOLYLINE") '(100 . "AcDbEntity") '(8 . "DefPoints") '(410 . "Model")
                 '(100 . "AcDbPolyline") '(90 . 4) '(70 . 1)
                 (list 10 x y) (list 10 (+ x (* 420 n)) y)
                 (list 10 (+ x (* 420 n)) (+ y (* 297 n))) (list 10 x (+ y (* 297 n)))
                 (list -3 (list "HP_TO" (cons 1000 so) '(1000 . "") (cons 1070 n)))))
  (entmake (list '(0 . "TEXT") '(8 . "DefPoints") '(410 . "Model") (list 10 x (+ y (* 303 n)) 0.0)
                 (cons 40 (* 8.0 n)) (cons 1 (strcat so " - TL 1/" (itoa n))))))

(defun HP:VUNGLAY ( / ds v so n lays moi ss vp dem)
  (setq ds (_hpv-ds) lays (_hpv-layout) moi nil dem 0)
  (foreach v ds
    (setq so (car v) n (cadr v))
    (cond
      ((and (member (strcase so) lays) (not (member so moi)))
       (princ (strcat "\n  Bo qua " so ": Layout da co san.")))
      (T
       (if (not (member so moi))
         (progn
           (command "_.-LAYOUT" "_N" so) (setvar "CTAB" so) (command "_.PSPACE")
           (if (setq ss (ssget "_X" (list '(0 . "VIEWPORT") (cons 410 so) '(-4 . ">") '(69 . 1))))
             (command "_.ERASE" ss ""))
           (setq moi (cons so moi) dem (1+ dem))))
       (setvar "CTAB" so) (command "_.PSPACE")
       (command "_.ZOOM" "_W" "_non" "-5,-5" "_non" "425,302")
       (command "_.MVIEW" "_non" "0,0" "_non" "420,297")
       (setq vp (entlast))
       (entmod (subst '(8 . "DefPoints") (assoc 8 (entget vp)) (entget vp)))
       (command "_.MSPACE")
       (setvar "CVPORT" (cdr (assoc 69 (entget vp))))
       (_hpv-tyle n)
       (command "_.ZOOM" "_C" "_non" (_hpv-pt (+ (caddr v) (* 210.0 n)) (+ (cadddr v) (* 148.5 n)))
                (strcat "1/" (itoa n) "xp"))
       (command "_.PSPACE")
       (command "_.MVIEW" "_L" "_ON" vp ""))))
  (setvar "CTAB" "Model")
  (princ (strcat "\nHPVUNGLAY: tao " (itoa dem) " Layout tu " (itoa (length ds)) " vung in."))
  dem)

(defun HP:VUNGIN (dir / ds v n x y f ok loi ctb trung)
  (setq ds (_hpv-ds) ok 0 loi 0 dir (vl-string-right-trim "\\/" dir)
        ctb (if (findfile "HP-KT-A3.ctb") "HP-KT-A3.ctb" nil))
  (if (null ctb)                     ; thu muc CTB khong nam trong duong tim cua findfile
    (setq ctb (if (and (getenv "PrinterStyleSheetDir")
                       (findfile (strcat (getenv "PrinterStyleSheetDir") "\\HP-KT-A3.ctb")))
                "HP-KT-A3.ctb"
                (progn (princ "\nCanh bao: khong thay HP-KT-A3.ctb, dung tam monochrome.ctb.") "monochrome.ctb"))))
  (setvar "CTAB" "Model")
  (command "_.UCS" "_W") (command "_.PLAN" "_W")
  (foreach v ds
    (setq n (cadr v) x (caddr v) y (cadddr v)
          f (strcat dir "\\" (vl-filename-base (getvar "DWGNAME")) " - Model - " (car v) " - TL" (itoa n) ".pdf"))
    (cond
      ((member f trung)
       (setq loi (1+ loi)) (princ (strcat "\n  LOI: 2 vung in trung so to va ty le: " (car v) " 1/" (itoa n))))
      (T
       (setq trung (cons f trung))
       (if (findfile f) (vl-file-delete f))
       (if (findfile f)
         (progn (setq loi (1+ loi)) (princ (strcat "\n  LOI: PDF dang mo, dong lai roi in: " f)))
         (progn
           (_hpv-tyle n)
           (command "_.-PLOT" "_Y" "Model" "DWG To PDF.pc3" "ISO full bleed A3 (420.00 x 297.00 MM)"
                    "_M" "_L" "_N" "_W" (_hpv-pt x y) (_hpv-pt (+ x (* 420.0 n)) (+ y (* 297.0 n)))
                    (strcat "1=" (itoa n)) "0,0" "_Y" ctb "_Y" "_A" f "_N" "_Y")
           (if (findfile f)
             (progn (setq ok (1+ ok)) (princ (strcat "\n  Da in: " f)))
             (progn (setq loi (1+ loi)) (princ (strcat "\n  LOI: khong in duoc " (car v))))))))))
  (princ (strcat "\nHPVUNGIN: in " (itoa ok) " vung, loi " (itoa loi) "."))
  ok)

; Chay ham loi, luon tra lai bien he thong ke ca khi bam ESC
(defun _hpv-chay (ham ts / *error* bien)
  (setq bien (mapcar '(lambda (b) (cons b (getvar b)))
                     '("CMDECHO" "FILEDIA" "BACKGROUNDPLOT" "ANNOAUTOSCALE" "OSMODE" "CLAYER" "CTAB" "CANNOSCALE")))
  (defun *error* (m)
    (command-s "_.UNDO" "_End")
    (foreach b bien (vl-catch-all-apply 'setvar (list (car b) (cdr b))))
    (if (and m (not (wcmatch (strcase m) "*CANCEL*,*QUIT*,*EXIT*"))) (princ (strcat "\nLoi: " m)))
    (princ))
  (setvar "CMDECHO" 0) (setvar "FILEDIA" 0) (setvar "BACKGROUNDPLOT" 0)
  (setvar "ANNOAUTOSCALE" 0) (setvar "OSMODE" 0)
  (command "_.UNDO" "_Begin")
  (apply ham ts)
  (command "_.UNDO" "_End")
  (foreach b bien (vl-catch-all-apply 'setvar (list (car b) (cdr b))))
  (princ))

(defun c:HPVUNG ( / so n p)
  (if (/= (getvar "CTAB") "Model")
    (princ "\nHay chuyen sang the Model roi go lai HPVUNG.")
    (progn
      (setq so (getstring "\nSo to (vd KT-01): "))
      (initget 6)
      (setq n (cond ((getint "\nMau so ty le, 1/... <50>: ")) (T 50)))
      (setq p (getpoint "\nGoc duoi trai cua vung in A3: "))
      (if (and p (/= so ""))
        (HP:VUNG so n (trans p 1 0))
        (princ "\nThieu so to hoac diem, khong ve gi."))))
  (princ))

(defun c:HPVUNGLAY ( ) (_hpv-chay 'HP:VUNGLAY nil))

(defun c:HPVUNGIN ( )
  (if (= (getvar "DWGTITLED") 0)
    (princ "\nHay luu ban ve truoc khi in.")
    (_hpv-chay 'HP:VUNGIN (list (getvar "DWGPREFIX"))))
  (princ))

(princ "\nDa nap: HPVUNG (dat vung in), HPVUNGLAY (sinh Layout), HPVUNGIN (in tu Model).")
(princ)
