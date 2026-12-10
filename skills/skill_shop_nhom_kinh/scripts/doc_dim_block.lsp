;;; Ham: (hp-doc-dim "duong_dan_ket_qua.txt" '("b9" "b5"))
;;; Cong dung: ghi Measurement + diem 13/14 cua moi DIMENSION trong block -> tim diem can chinh profile
;;; Chay trong AutoCAD dang mo (MCP execute_lisp). Ngay viet: 10/12/2026
(defun hp-doc-dim (out blks / f e d)
  (setq f (open out "w"))
  (foreach b blks
    (write-line (strcat "#" b) f)
    (setq e (entnext (tblobjname "BLOCK" b)))
    (while e
      (setq d (entget e))
      (if (= (cdr (assoc 0 d)) "DIMENSION")
        (write-line (strcat (rtos (vla-get-Measurement (vlax-ename->vla-object e)) 2 1)
                            " LSF=" (rtos (vla-get-LinearScaleFactor (vlax-ename->vla-object e)) 2 3)
                            " " (rtos (cadr (assoc 13 d)) 2 1) "," (rtos (caddr (assoc 13 d)) 2 1)
                            " > " (rtos (cadr (assoc 14 d)) 2 1) "," (rtos (caddr (assoc 14 d)) 2 1)) f))
      (setq e (entnext e))))
  (close f) (princ))
