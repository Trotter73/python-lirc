from setuptools import setup, Extension
from Cython.Build import cythonize


lirc_ext = Extension(
    'lirc',
    libraries=['lirc_client'],
    sources=['lirc/lirc.pyx']
)

setup(
    name='python-lirc',
    version='1.2.4',
    description='Python bindings for LIRC.',
    author='Thomas Preston',
    author_email='thomasmarkpreston@gmail.com',
    license='GPLv3+',
    url='https://github.com/Trotter73/python-lirc',
    ext_modules=cythonize([lirc_ext], language_level=3),
    zip_safe=False,
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    python_requires='>=3.7',
    classifiers=[
        "License :: OSI Approved :: GNU General Public License v3 or later "
        "(GPLv3+)",
        "Programming Language :: Cython",
        "Programming Language :: Python :: 3",
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    keywords='lirc cython remote ir infrared',
)
