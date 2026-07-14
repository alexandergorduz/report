from typing import Tuple

from fpdf import FPDF




class Report:
    """
    Class Report for creating simple report object.
    """


    def __init__(self, image_width: int = 144) -> None:
        """
        Initialize the Report class.

        Args:
            image_width (int, optional): The width of the images in the report.
                Defaults to 144.
        """

        self.pdf = FPDF()
        self.image_width = image_width
        self.content = []


    def append(self, element: Tuple) -> None:
        """
        Performs an adding the element to the content list.

        Args:
            element (Tuple): The element to be added.
        """

        self.content.append(element)


    def _add_header(self, text: str, level: str) -> None:
        """
        Performs an adding the header element.

        Args:
            text (str): The text of the element.
            level (str): The level of the element.
        """

        if level == "H1":

            self.pdf.ln(3)
            self.pdf.set_font("Times", "B", 16)
            self.pdf.cell(0, 10, txt=text, ln=True, align="C")

        elif level == "H2":

            self.pdf.ln(5)
            self.pdf.set_font("Times", "B", 14)
            self.pdf.cell(0, 10, txt=text, ln=True)


    def _add_text(self, text: str) -> None:
        """
        Performs an adding the text element.

        Args:
            text (str): The text of the element.
        """

        self.pdf.set_font("Times", size=12)
        self.pdf.cell(0, 10, txt=text, ln=True)


    def _add_image(self, path: str, description: str) -> None:
        """
        Performs an adding the image element.

        Args:
            path (str): The path to the image.
            description (str): The description of the image.
        """

        margin = (self.pdf.w - self.image_width) / 2
        self.pdf.set_x(margin)
        self.pdf.image(path, w=self.image_width)
        self.pdf.set_x(self.pdf.l_margin)
        self.pdf.set_font("Times", size=12)
        self.pdf.cell(0, 10, txt=description, ln=True, align="C")


    def render(self, filename: str) -> None:
        """
        Performs a rendering report object into file.

        Args:
            filename (str): The name of the file to save the report.
        """

        self.pdf.add_page()

        for element in self.content:

            element_type, *element_content = element

            if element_type in ["H1", "H2"]:

                self._add_header(element_content[0], element_type)

            elif element_type == "NOTE":

                self._add_text(element_content[0])

            elif element_type == "IMG":

                self._add_image(element_content[0], element_content[1])

        self.pdf.output(filename)