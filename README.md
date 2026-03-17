# Fossil Fuel Non-proliferation Treaty Initiative's Monitoring Dashboard

## 1. Intro

This repository holds the source code for the Fossil Fuel Non-Proliferation Treaty Initiative (TI) (https://fossilfueltreaty.org/) monitoring dashboard (https://ffnpti-dashboard.streamlit.app/). The purpose with this repository is to design and deploy a monitoring dashboard that can help the TI to track progress towards its strategies and objectives. The dashboard relies on data from sources, such as strategic documents, web statistics, and TI’s monitoring efforts in accordance to an outcome mapping approach. Data needs to be updated regularly to reflect a current and accurate situation for the TI. The current version of the dashboard has three sections or key areas that reflect TI's operations:  

- Endorsements from key stakeholders and current status for internal engagement strategies
- Social media
- Monitoring data based on outcome mapping approach and designed progress markers


## 2. Administering the dashboard

The dashboard is built in a Python environment and relies on a few open source packages - Pandas (data structures and data management), Plotly (graphing and visualisation), Streamlit (web struture and online hosting), and Github (online storage and version control). These are further explained below. 

### 2.1 Prerequisites and installing 
* You need to have the following installed:
    - Python 3.6 or higher
    - Other software stated in the requirements.txt file
    - Git (and access to repository - https://github.com/NeronJ/ffnpti_dashboard.git). You need to be invited. 
* To install the dashboard you need to clone the repository to your local computer.
* Run application:
    - Navigate to the project directory and run the following command in your terminal:
        - 'streamlit run app.py'
        - This will start a local server; you can view the app by navigating to the local URL provided in your terminal.

### 2.2 Data sources
The dashboard is dependent on data from TI's operations. This includes:
1. Annual statistics on endorsements from key stakeholders; 
2. Statistics on various TI engagements on country level;
3. Monthly statistics on social media followers;
4. Recorded progress markers from outcome harvest approach.

### 2.3 Updating dashboard
To update the dashboard you need to collect and store data the above mentioned data, relocate the repository to the online git repository, and update the streamlit web page to display the dashboard with the new data. The detailed steps for each task follows below:

#### 2.3.1 Collect, update and store data from TI processes
- There are currently four data sets that need to the updated:
    - endorsement statistics
    - engagement statistics
    - social media statistics
    - progress markers statistics
- Manually update the underlying repository/spreadsheet for all sources - located in the '/data' folder in this repository. This need to be done by assigned TI staff on a regular and predetermined basis. Note that the progress markers data set should be stored as a csv file. 
- It is important that the current formats and structures in the spreadsheets are kept intact in order for the dashboard to work as intended. <u><i>Do not modify, delete, or rename any of the spreadsheets or columns and do not include unintended data in any of the data sets</i></u>.

##### 2.3.1.1 Outcome Journal - Excel functions and macros.
- The spreadsheet for progress marker statistics contains tabular data that follows the Outcome Mapping terminology. This document has several functions to make data collection easier and ensure data quality. These functions include lookups and dropdowns with predefined response options. You can change these options in a hidden sheet named ‘lookup’. The password to access lock cell is ‘ti’. Note that the response category 'Progress markers' have a conditional dropdown on the selection of 'Boundary partner'. Hence, if no 'Boundary partner' is selected no 'Progress marker' can be chosen. The structure for this functionality is placed under the hidden 'lookup' sheet under 'conditional_dropdown_structure'. The current volume of possible input is 220. It additional observations need to be include simply add more precoded rows to the 'outcome_journal' sheet. 

#### 2.3.2 Altering theme - colours, fonts, backgrounds
- Styling of colors, fonts, and general configurations are made in the file 'config.toml'.

#### 2.3.3 Transfer updated local repository to the online Git repository
- To relocate the local repository with the updated data sets to the online git repository, you need to use the git commands to add, commit, and push the changes to the remote repository. However, for this to work you need to have Git installed and be connected to the relevant Git repository. Alternatively, you can use the GitHub web page to upload the files manually.

#### 2.3.4 Setup and deploy dashboard
- To deploy your app to the cloud, you need to have a GitHub account and a Streamlit account. You also need to create a repository on GitHub and link it to your Streamlit account. Then, you need to push your app code and any dependencies, such as data files like requirements.txt, to the GitHub repository. Finally, you need to deploy your app via Streamlits cloud service - https://share.streamlit.io/. You do this by selecting the repository, branch, and file that you want to deploy. Streamlit will automatically build and deploy your app, and generate a unique URL for it. You can see the status and logs of your deployment on the dashboard. The deployment process usually takes a few minutes, depending on the size and complexity of your app.

#### 2.3.5 Update dashboard to display new data
- This is usually done automatically once the updated data is uploaded to the online Git repository. However, sometimes you will need to relaunch your dashboard to get the updates. You do this by rebooting your application on streamlit cloud. 

#### 2.3.6 Invite members to the dashboard
- To invite members to the dashboard you need to visit the admin page on Streamlits webpage and chose the relevant app, in this case the dashboard. You can then chose 'Settings' and then 'Sharing'. Here you can select who gets acceess and also send invites to their emails. You can manage your collaborators and revoke their access at any time by clicking on the Share button and selecting the Manage collaborators option.


### 3. Key software packages include:
* Python - https://www.python.org/. Python is a popular, general-purpose, and high-level programming language that supports multiple paradigms such as object-oriented, imperative, functional, and procedural. Python is known for its readability, simplicity, and large standard library that provides a wide range of modules and packages for various tasks. Python is also widely used for data science, web development, automation, and scripting.
* Pandas - https://pandas.pydata.org/. Pandas is a Python library that provides fast, flexible, and expressive data structures and tools for data analysis and manipulation. Pandas is built on top of NumPy and offers high-level operations and methods for working with tabular, time series, and multidimensional data. Pandas also supports various input and output formats, such as CSV, Excel, SQL, JSON, and HDF5.
* NumPy - https://numpy.org/. NumPy is a Python library that provides fundamental and efficient data structures and functions for scientific computing with Python. NumPy offers n-dimensional array objects, linear algebra, random number generation, Fourier transform, and more. NumPy is the core library for numerical and mathematical operations in the Python ecosystem and serves as the basis for many other libraries such as Pandas, SciPy, Matplotlib, and scikit-learn.
* Plotly - https://plotly.com/. Plotly is a Python library that enables interactive, open-source, and web-based visualization of data. Plotly supports over 40 types of charts and graphs, such as line, bar, scatter, pie, histogram, box, map, and 3D plots. Plotly also integrates with other libraries and frameworks, such as Dash, Flask, Django, Jupyter, and pandas. Plotly allows users to create, share, and embed stunning and responsive data visualizations in web applications or standalone HTML files.
* Matplotlib - https://matplotlib.org/. Matplotlib is a Python library that provides low-level and comprehensive plotting capabilities for creating static, animated, and interactive data visualizations in Python. Matplotlib supports various types of plots, such as line, scatter, bar, pie, histogram, contour, surface, quiver, and more. Matplotlib also offers customization options for axes, grids, legends, labels, colors, styles, and formats. Matplotlib is the most widely used plotting library in the Python community and works well with other libraries such as NumPy, Pandas, and SciPy.
* Streamlit - https://streamlit.io/. Streamlit is a Python framework that allows users to create and deploy beautiful and interactive web applications for data science and machine learning in minutes. Streamlit simplifies the web development process by using a script-based approach that requires no HTML, CSS, or JavaScript knowledge. Streamlit also supports various Python libraries and data sources, such as pandas, NumPy, plotly, matplotlib, scikit-learn, PyTorch, and more. Streamlit is an open-source and easy-to-use tool for building and sharing data apps with others.
* Country converter - https://github.com/IndEcol/country_converter. Country converter is a Python package that helps users to convert and match country names between different classifications and naming versions. Country converter uses regular expressions to match country names and provides various classification schemes, such as ISO, UN, EU, OECD, continents, and regions. Country converter can also be used to build aggregation matrices between different classifications for data analysis and visualization purposes.
