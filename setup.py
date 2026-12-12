from setuptools import find_packages, setup
from typing import List

def get_requirements(file_path:str)->List[str]:
    '''
    This function will return the list of requirements
    '''
    with open(file_path) as file_obj:
        requirements=[req.strip() for req in file_obj.readlines()]
    return [req for req in requirements if req and req != '-e .']


setup(name="ML_Project",version="0.0.1",
      author="Shripad",
      author_email="shripad0618@gmail.com",
      packages=find_packages(),
      install_requires=get_requirements('requirements.txt'))