
from roboflow import Roboflow
rf = Roboflow(api_key="q7Mjq4tlCmtAP5V8ca7r")
project = rf.workspace("srm-ahou5").project("glaucoma-sdryt")
version = project.version(1)
dataset = version.download("folder")
                