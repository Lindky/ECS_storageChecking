ECS Project Size Review Tool

Files:
- make_report.py: generates the final HTML report
- template.html: HTML structure
- style.css: page styling
- script.js: search, reset, checkbox, and export behavior
- s3_project_size_report.example.csv: example input CSV

Usage:
1. Put your real s3_project_size_report.csv in this folder.
2. Run:
   python make_report.py --input s3_project_size_report.csv --output ecs_project_size_review.html

3. Open ecs_project_size_review.html in a browser.

If you are using WSL:
   explorer.exe ecs_project_size_review.html
