import os
import allure

class Screenshot:
    def attach_screenshot(page, request, label="Screenshot"):
        class_name = request.node.cls.__name__ if request.node.cls else "NoClass"
        method_name = request.node.name
        filename = f"{class_name}_{method_name}.png"
        path = os.path.join("reports/screenshots", filename)

        page.screenshot(path=path)
        allure.attach.file(path, name=label, attachment_type=allure.attachment_type.PNG)