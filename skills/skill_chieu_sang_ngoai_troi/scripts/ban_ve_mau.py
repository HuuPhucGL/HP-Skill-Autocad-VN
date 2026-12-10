# -*- coding: utf-8 -*-
"""Ve + in ban ve mau cua skill_chieu_sang_ngoai_troi (SO LIEU GIA DINH) bang accoreconsole.
Chay tu PowerShell: python ban_ve_mau.py   (ham ve nam trong thu_vien/mau_me.py). Ngay viet: 10/12/2026"""
import os, sys, subprocess
TV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "skill_shop_drawing_chung", "scripts", "thu_vien")
subprocess.run([sys.executable, os.path.join(TV, "chay_thu.py"), "skill_chieu_sang_ngoai_troi"])
