"""Assemble web/index.html from web/app.html, web/base.css and web/pig.html.
Data is not embedded: the page loads the backend's committed results (StealthOperation/Piggy_AI out/) at runtime.
"""
app = open("web/app.html").read()
app = app.replace("/*BASE_CSS*/", open("web/base.css").read())
app = app.replace("<!--PIG_TEMPLATE-->", open("web/pig.html").read())
open("web/index.html", "w").write(app)
print("built web/index.html")
