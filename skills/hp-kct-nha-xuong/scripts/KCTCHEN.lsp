;;; ============================================================
;;; KCTCHEN.LSP - Chen chi tiet thu vien ket cau thep KCT
;;; Lenh      : KCTCHEN  (chen 1 chi tiet theo ma)
;;;             KCTTIM   (liet ke cac ma co chua tu khoa trong 1 nhom)
;;;             KCTTHUMUC (chon lai thu muc thu vien)
;;; Cong dung : Lay chi tiet KCT-<NHOM>-... tu thu vien KCT chen vao ban ve dang mo.
;;; Cach dung : APPLOAD -> chon KCTCHEN.lsp -> go KCTCHEN -> nhap ma, vd: NEO-DUNG-M24x750
;;;             (co the go du "KCT-NEO-DUNG-M24x750"). Cai bang cai_dat.ps1 thi khong hoi thu muc; cai tay thi lan dau chon file KCT-MA.txt.
;;; Ghi chu   : Block ve 1:1 mm. Chu va kich thuoc la Annotative (ty le 1:1..1:50 + ty le goc),
;;;             tu co theo ty le viewport. Ty le goc xem cot "Ty le in goc" trong DANH MUC THU VIEN KCT.xlsx.
;;;             Moi chi tiet la 1 file nho trong thu muc con "CHI TIET", lenh chi nap dung chi tiet can chen.
;;;             Danh sach ma doc tu KCT-MA.txt.
;;; Ngay viet : 11/12/2026 - sua 18/12/2026 (KCTTIM khong phan biet chu hoa/thuong)
;;;             sua 22/12/2026 (nap tung chi tiet thay vi nap ca nhom, ban ve khong bi phinh;
;;;             don vi block la mm, luon chen ty le 1:1)
;;;             sua 24/12/2026 (tu nhan thu muc cai HP-KCT)
;;; ============================================================

;; thu muc thu vien: 1) da nho tu lan truoc  2) %USERPROFILE%\HP-KCT do cai_dat.ps1 tao  3) hoi nguoi dung
(defun kct:thumuc (/ f m)
  (setq f (getenv "KCT_THUVIEN") m (strcat (getenv "USERPROFILE") "\\HP-KCT"))
  (cond
    ((and f (/= f "") (findfile (strcat f "\\KCT-MA.txt"))) f)
    ((and (/= f "") (findfile (strcat m "\\KCT-MA.txt"))) (setenv "KCT_THUVIEN" m) m)
    (T (princ "\nChon file KCT-MA.txt trong thu muc thu vien KCT...")
      (setq f (getfiled "Chon file KCT-MA.txt trong thu vien KCT" "" "txt" 0))
      (if f (progn (setq f (vl-filename-directory f)) (setenv "KCT_THUVIEN" f)))
      f)))

;; doc danh sach ma tu KCT-MA.txt (dung ten goc, chu x thuong)
(defun kct:dsma (/ dir f s l)
  (if (and (setq dir (kct:thumuc)) (setq f (open (strcat dir "\\KCT-MA.txt") "r")))
    (progn (while (setq s (read-line f)) (if (/= s "") (setq l (cons s l)))) (close f)))
  (if (not l) (princ "\nKhong doc duoc KCT-MA.txt trong thu muc thu vien."))
  (reverse l))

;; tim ten dung cua ma (khong phan biet chu hoa/thuong), nil neu khong co
(defun kct:tenma (ma / r)
  (foreach x (kct:dsma) (if (= (strcase x) (strcase ma)) (setq r x)))
  r)

;; chuoi dua vao lenh -INSERT: ten block neu ban ve da co, khong thi ten=duong dan file chi tiet
(defun kct:nguon (ten / fil)
  (cond
    ((tblsearch "BLOCK" ten) ten)
    ((findfile (setq fil (strcat (cond ((kct:thumuc)) ("")) "\\CHI TIET\\" ten ".dwg"))) (strcat ten "=" fil))
    (T (princ (strcat "\nKhong thay file: " fil)) nil)))

(defun kct:chuanma (s)
  (setq s (strcase (vl-string-trim " " s)))
  (if (/= (substr s 1 4) "KCT-") (setq s (strcat "KCT-" s)))
  s)

(defun kct:nhom (ma / p)
  (setq p (vl-string-search "-" ma 4))
  (if p (substr ma 5 (- p 4)) (substr ma 5)))

(defun c:KCTCHEN (/ ma ten ng ce at cu e d)
  (setq ma (getstring T "\nNhap ma chi tiet (vd NEO-DUNG-M24x750): "))
  (if (/= ma "")
    (progn
      (setq ma (kct:chuanma ma) ten (kct:tenma ma))
      (setq ce (getvar "CMDECHO") at (getvar "ATTREQ") cu (entlast))
      (setvar "CMDECHO" 0) (setvar "ATTREQ" 0)
      (command "_.UNDO" "_BE")
      (if ten
        (if (setq ng (kct:nguon ten))
          (progn (setvar "CMDECHO" 1)
            (princ "\nChon diem chen: ")
            (command "_.-INSERT" ng "_S" 1 "_R" 0 pause)
            (setq e (entlast))
            ;; ep ty le 1:1, phong khi don vi ban ve (INSUNITS) khac mm lam AutoCAD tu nhan he so
            (if (and e (not (equal e cu)) (= (cdr (assoc 2 (setq d (entget e)))) ten))
              (progn (foreach k '(41 42 43) (setq d (subst (cons k 1.0) (assoc k d) d))) (entmod d)))))
        (progn (princ (strcat "\nKhong co ma " ma ". Cac ma gan dung:"))
          (kct:liet (kct:nhom ma) (substr ma (+ 6 (strlen (kct:nhom ma)))))))
      (command "_.UNDO" "_E")
      (setvar "ATTREQ" at) (setvar "CMDECHO" ce)))
  (princ))

(defun kct:liet (nhom tu / n i)
  (setq i 0 tu (strcase tu))
  (foreach x (kct:dsma)
    (setq n (strcase x))                   ; so sanh chu hoa de khong phan biet x/X
    (if (and (wcmatch n (strcat "KCT-" nhom "-*")) (wcmatch n (strcat "*" tu "*")))
      (progn (princ (strcat "\n  " x)) (setq i (1+ i)))))
  (princ (strcat "\n" (itoa i) " ma.")))

(defun c:KCTTIM (/ nhom tu)
  (setq nhom (strcase (getstring "\nNhom (NEO CC CK KK GC GM GX XV XM CN CT TB TL TON CD): ")))
  (setq tu (getstring T "\nTu khoa (Enter = tat ca): "))
  (kct:liet nhom tu)
  (princ))

(defun c:KCTTHUMUC () (setenv "KCT_THUVIEN" "") (kct:thumuc) (princ))

(vl-load-com)
(princ "\nDa nap KCTCHEN: lenh KCTCHEN, KCTTIM, KCTTHUMUC.")
(princ)
