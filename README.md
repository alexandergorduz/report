# Report module

Simple PDF report builder from headers, notes, and images.

Requires `fpdf`.

---

## Report

Builds a PDF by appending typed elements, then rendering them to a file. Images are centered at a fixed width; H1 headers are centered, H2 and notes use left alignment.

```python
from report import Report

report = Report(image_width=144)
report.append(("H1", "Model Monitoring Report"))
report.append(("H2", "Predictors"))
report.append(("NOTE", "PSI and NA checks for the latest batch."))
report.append(("IMG", "psi_chart.png", "PSI by predictor"))
report.render("monitoring_report.pdf")
```

| Method | Description |
|--------|-------------|
| `__init__(image_width=144)` | `image_width` sets the width of images in the report. |
| `append(element)` | Adds an element tuple to the content list. |
| `render(filename)` | Renders the report to a PDF file. |

Element types:

- **H1** — centered title (`("H1", text)`)
- **H2** — section header (`("H2", text)`)
- **NOTE** — body text (`("NOTE", text)`)
- **IMG** — centered image with caption (`("IMG", path, description)`)
