;;; Ham: (hp-in-thu "Ten layout" "C:/.../ra.pdf")
;;; Cong dung: in thu Layout theo Page Setup hien hanh ra PDF de kiem chung. Ngay viet: 10/12/2026
(defun hp-in-thu (lo pdf)
  (setvar "CTAB" lo) (setvar "BACKGROUNDPLOT" 0) (setvar "FILEDIA" 0)
  (command "_.-PLOT" "_N" lo "" "DWG To PDF.pc3" pdf "_N" "_Y")
  (setvar "FILEDIA" 1) (princ))
