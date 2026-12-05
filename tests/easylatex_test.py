import unittest
import sys
sys.path.append(".")
from src.experimentele_tools_package import easylatex as LATEX

class EasyLatexTest(unittest.TestCase):

    def setUp(self):
        self.test_table = ""
        self.test_table += "\\begin{table}[h!]\n"
        self.test_table += "\t\\centering\n"
        self.test_table += "\t\\caption{Dit is een tabel}\n"
        self.test_table += "\t\\begin{tabular}{|c|c|c|c|}\n"
        self.test_table += "\t\t\\hline\n"
        self.test_table += "\t\t$f$ [Hz] & $|x|$ [mm] $\\pm 1\\% & $\\phi$ [$^\\circ$] $\\pm 5\\%$ & $R = \\frac{U}{I}\\ [\\frac{\\volt}{\\ampere}]$ \\\\\n"
        self.test_table += "\t\t\\hline\\hline\n"
        self.test_table += "\t\ta_11 & a_21 & a_31 & a_41 \\\\\n"
        self.test_table += "\t\t\\hline\n"
        self.test_table += "\t\ta_12 & a_22 & a_32 & a_42 \\\\\n"
        self.test_table += "\t\t\\hline\n"
        self.test_table += "\t\ta_13 & a_23 & a_33 & a_43 \\\\\n"
        self.test_table += "\t\t\\hline\n"
        self.test_table += "\t\ta_14 & a_24 & a_34 & a_44 \\\\\n"
        self.test_table += "\t\t\\hline\n"
        self.test_table += "\t\ta_15 & a_25 & a_35 & a_45 \\\\\n"
        self.test_table += "\t\t\\hline\n"
        self.test_table += "\t\\end{tabular}\n"
        self.test_table += "\t\\label{tab:tabel1}\n"
        self.test_table += "\\end{table}"

        self.header = ["$f$ [Hz]", "$|x|$ [mm] $\\pm 1\\%", "$\\phi$ [$^\\circ$] $\\pm 5\\%$", "$R = \\frac{U}{I}\\ [\\frac{\\volt}{\\ampere}]$"]
        kol1 = ["a_11", "a_12", "a_13", "a_14", "a_15"]
        kol2 = ["a_21", "a_22", "a_23", "a_24", "a_25"]
        kol3 = ["a_31", "a_32", "a_33", "a_34", "a_35"]
        kol4 = ["a_41", "a_42", "a_43", "a_44", "a_45"]
        self.data = [kol1, kol2, kol3, kol4]



    def test_generate_latex_table(self):
        table = LATEX.generate_latex_table(self.data, self.header, "Dit is een tabel", "tabel1")
        self.assertEqual(self.test_table, table)



    def test_generate_latex_table_polars(self):
        pass



    def test_generate_latext_table_pandas(self):
        pass


        