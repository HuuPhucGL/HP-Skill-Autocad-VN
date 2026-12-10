;;; Lenh: (hp-xuat-dxf "duong_dan.dxf" "LAYER" so_dinh_toi_thieu) - xuat polyline kin (duong cat) ra DXF 1:1 cho may cat
;;; Chay ngam accoreconsole tren ban sao. Ngay viet: 10/12/2026
(defun hp-xuat-dxf (out lop nmin / ss i e kq)
  (setvar "CTAB" "Model") (setq kq (ssadd))
  (if (setq ss (ssget "_X" (list '(0 . "LWPOLYLINE") (cons 8 lop) '(410 . "Model"))))
    (progn (setq i 0) (while (< i (sslength ss)) (setq e (ssname ss i))
      (if (and (= 1 (logand 1 (cdr (assoc 70 (entget e))))) (>= (cdr (assoc 90 (entget e))) nmin)) (ssadd e kq)) (setq i (1+ i)))))
  (if (> (sslength kq) 0) (command "_.DXFOUT" out "_O" kq "" "16"))
  (princ))
