import os
import os.path
import shutil
import re
import compileall

BUILD_PATH = 'dist/'
PROJECT_PATH = 'src/'


# copy project files
def ignore(src, files):
    results = []
    for f in files:
        if re.match(r'\..*', f) and f not in ['build', 'dist']:
            results.append(f)
    return results


src = PROJECT_PATH
dst = BUILD_PATH
dst_dir = os.path.dirname(dst)
if os.path.isdir(BUILD_PATH):
    shutil.rmtree(BUILD_PATH)
os.makedirs(BUILD_PATH)
shutil.copytree(src, dst, ignore=ignore)

# compile python source
compileall.compile_dir(BUILD_PATH, quiet=0, force=True)
for fs in os.walk(BUILD_PATH):
    for f in fs[2]:
        if re.match(r".*\.py$", f):
            f_f = fs[0] + '/' + f
            os.remove(f_f)
