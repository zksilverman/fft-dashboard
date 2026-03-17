import streamlit as st
import numpy as np
import pandas as pd
import random
import warnings
import pydeck as pdk
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
from plotly.tools import make_subplots
from PIL import Image

# from openpyxl import Workbook
# from openpyxl.worksheet.datavalidation import DataValidation
from utils import add_logo, convert_df, get_iso_code

warnings.filterwarnings("ignore", category=UserWarning, module="openpyxl")

## config of streamlit
st.set_page_config(layout="wide")
hide_streamlit_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            </style>
            """
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

## reconfigure images that are downloaded
download_config = {"toImageButtonOptions": {"width": None, "height": None}}

## Open local data files
## df for endorsements
df_endorsement = pd.read_excel("data/internal_data.xlsx", sheet_name="endorsement")
## df for engagement
df_engagement = pd.read_excel("data/internal_data.xlsx", sheet_name="engagement")
df_engagement = df_engagement[
    [
        "Country",
        "Core Group Target Country",
        # "Group",
        "Endorsed",
        "Regional influence",
        "Date of next election",
        "2025 Campaign/Comms Priority",
        "# Orgs in Network",
        "Cities & Sub-nationals",
        "MPs",
        "Champions",
        # "Political outreach priority",
        # "Campaign or comms priority",
        # "Goal for engagement",
        # "Contacted by Vanuatu & Tuvalu",
        # "Support team lead",
    ]
]
df_engagement = df_engagement.rename(
    columns={
        "Date of next election": "Next election",
        "# Orgs in Network": "Number of organisations in network",
        "MPs": "Members of parliament",
    }
)

# populate nan with placeholders for map
df_engagement.fillna("None", inplace=True)


## convert country name
# df_engagement["iso_code"] = df_engagement["Country"].apply(get_iso_code)
## df for social media
df_social = pd.read_excel("data/internal_data.xlsx", sheet_name="social_media_follow")
## df for progress markers
# df_pm = pd.read_excel(
#    "data/outcome_journal_data.xlsx", sheet_name="outcome_journal", skiprows=1
# )

df_pm = pd.read_csv("data/outcome_journal_data.csv", skiprows=1)
df_pm = df_pm.rename(
    columns={
        """Progress Marker
DO NOT COPY PASTE IN THIS COLUMN.
NOTE THAT BOUNDARY PARTNER NEED TO BE PRE-SELECTED TO GIVE YOU THE RIGHT SET OF OPTIONS""": "Progress Marker",
    }
)
df_pm = df_pm[df_pm["Approved by focal point"] == "Yes"]

## global ti colors
ti_colors = ["#fd4a2a", "#3336b8", "#3cc17e", "#f4c443", "#000000", "#FD3DB5"]

###################################
######### INTRO SECTION ###########
###################################

## logo section
image = Image.open("ffnpt_logo.png")
col1, col2 = st.columns([1, 6])
# col2.image('https://images.squarespace-cdn.com/content/v1/5dd3cc5b7fd99372fbb04561/11220443-3caa-4681-9e3c-b518097ea2d0/Official+logo_fullname_fullcolour_for+dark+bg+-+no+outline%40FFNPT.png?format=100w',use_column_width='auto', width=200,)
col1.image(image)

st.markdown("## Fossil Fuel Treaty Initative's Monitoring Dashboard")
st.markdown("#### Introduction")
st.markdown(
     """This dashboard provides an overview of the Fossil Fuel Treaty Initiativ's (TI) monitoring data in three sections:\n * Endorsements and engagement from/with key stakeholders, such as governments, civil society, and the public;\n* Social media traffic through various social media platforms\n* Monitoring data from the TI's outcome mapping approach \n\n Each section contains interactive charts and graphs that display relevant data and indicators, such as the number of endorsers, the reach and engagement of social media posts, and the outcomes and changes that have been identified and verified by the TI team. You can explore the dashboard by clicking on the carets (⋁⋀) and various configuration sections under each section. You can also configure by hovering over the elements to see more details. You can also download the figures for reports as png images.\nThe dashboard is updated regularly with the latest data and information from the TI international operations. The data sources include the TI’s website, social media accounts, and outcome mapping online journal. The dashboard is designed to be user-friendly and accessible, but if you have any questions or feedback, please let us know by contacting zoe@fossilfueltreaty.org"""
)


####################################################
######## ENDORSEMENT & ENGAGEMENT SECTION ##########
####################################################

with st.expander("Endorsement & engagement", expanded=True):
    st.markdown("#### Treaty endorsement")
    intro_col_1, dummy, intro_col_2 = st.columns([1.2, 0.4, 1])
    with intro_col_1:
        st.markdown(
            """This section provides an overview of the project’s endorsements and engagement in various contexts. You can explore the data in different ways, such as aggregations, over time and geographical coverages. All graphs are interactive and you can customise the data with the dropdowns and/or by selecting or de-selecting specific data categories directly in the graphs. The sources to these graphs are the TI’s endorsement statistics and the TI’s engagements dataset. """
        )
    with intro_col_2:
        drop_endorse = st.multiselect(
            "Select indicator/s",
            df_endorsement.columns.drop(["status", "year"]),
            default=["Nation States", "Cities & Subnationals"],
        )

    eng_col_1, dummy, eng_col_2 = st.columns([4, 0.2, 2.5])
    with eng_col_1:
        fig = px.line(
            df_endorsement,
            x="year",
            y=drop_endorse,
            log_y=True,
            markers=True,
            color_discrete_sequence=ti_colors,
            width=900,
            height=500,
            title="Number of endorsements between {}-{}".format(
                df_endorsement.year.min(), df_endorsement.year.max()
            ),
        )
        fig.update_layout(
            yaxis_title="endorsements (log)",
        )
        fig.update_xaxes(dtick="M12")
        st.plotly_chart(fig, use_container_width=True, config=download_config)
    with eng_col_2:
        fig = px.bar(
            df_endorsement,
            x="year",
            y=drop_endorse,
            # log_y=True,
            color_discrete_sequence=ti_colors,
            height=500,
            text="value",
            title="Number of endorsements between {}-{}".format(
                df_endorsement.year.min(), df_endorsement.year.max()
            ),
        )
        fig.update_layout(
            yaxis_title="endorsements (absolute)",
        )
        fig.update_traces(marker_line_color="black")
        st.plotly_chart(fig, use_container_width=True, config=download_config)

    st.markdown("#### Treaty team engagement")
    eng_col_1, dummy, eng_col_2 = st.columns([1.5, 0.1, 4])
    color_dict = {
        "0. A TREATY COUNTRY": "#fd4a2a",
        "1. HIGH": "#3cc17e",
        "1. TOP PRIORITY PUBLIC CAMPAIGN": "#3cc17e",
        "2. NON-PRODUCERS IN THE MULTILATERAL SPACE": "#a3e287",
        "2. PUBLIC CAMPAIGN": "#a3e287",
        "3. PRODUCERS": "#f4c443",
        "3. INSIDE-TRACK DIPLOMATIC ENGAGEMENT": "#f4c443",
        "4. GLOBAL NORTH CHAMPIONS": "#ff8f00",
        "4. NOT A PRIORITY": "#eef0f6",
        "5. NOT A PRIORITY": "#eef0f6",
        "YES": "#fd4a2a",
        "None": "#eef0f6",
    }
    with eng_col_1:
        st.markdown(
            """This graph shows geographic data of the project’s engagement data. You can see the project’s strategic priorities, communication priorities, engagement goals for each country. The map is interactive and you can select a country to view more details about the project’s activities and outcomes in that country. Note that if a country cannot be selected, it means that there is no data available for the selected varible."""
        )
        drop_endorse = st.selectbox(
            "Select indicator",
            df_engagement.columns.drop(
                [
                    "Country",
                ]
            ),
        )
    with eng_col_2:
        ## customise colors to ti data
        fig = px.choropleth(
            data_frame=df_engagement,
            locations="Country",
            locationmode="country names",
            color=drop_endorse,
            color_continuous_scale="Blues",
            color_discrete_map=color_dict,
        )
        fig.update_layout(
            margin={"r": 0, "t": 0, "l": 0, "b": 10},
            width=800,
            height=500,
            geo=dict(bgcolor="rgba(0,0,0,0)"),
            legend=dict(
                orientation="h",  # Horizontal orientation
                yanchor="bottom",
                y=-0.2,  # Position legend above the bottom
                xanchor="right",
                x=0.9,  # Position legend to the right
            ),
        )
        fig.update_geos(lataxis_range=[-59, 90])
        st.plotly_chart(fig, use_container_width=True, config=download_config)

        ## grouped on region
        ## #df_grouped = df_engagement.groupby("Region")["Outreach priority"].value_counts()
        ## df_grouped = df_engagement.groupby("Region")[drop_endorse].value_counts()
        ## # Reshape the data into a format suitable for plotly.express
        ## df_unstacked = df_grouped.unstack()
        ## # Create a stacked bar chart with plotly.express
        ## fig = px.bar(df_unstacked, x=df_unstacked.index, y=df_unstacked.columns, color_discrete_sequence=ti_colors,)
        ## # Customize the title, legend, and labels
        ## fig.update_layout(title="Outreach Counts by Region", legend_title="Outreach priority", xaxis_title="Region", yaxis_title="Count",)
        ## fig.update_traces(marker_line_color='black')
        ## st.plotly_chart(fig, use_container_width=True)


####################################################
################## SOCIAL MEDIA  ###################
####################################################

with st.expander("Social media", expanded=True):
    st.markdown("### Social media tracking")
    social_col_1, dummy, social_col_2 = st.columns([2, 0.3, 6])
    with social_col_1:
        st.markdown(
            "This section displays the number of followers for the project’s social media accounts over time. You can see how the project’s online presence has grown and changed across different platforms, such as Facebook, Twitter, Instagram, and LinkedIn. The graph is interactive and you can select or de-select the platforms to compare the data. BlueSky data was added in 2025. "
        )
    with social_col_2:
        fig = px.line(
            df_social,
            x="Date",
            y="Followers",
            # log_y=True,
            markers=True,
            color="Social media platform",
            color_discrete_sequence=ti_colors,
            width=1200,
            height=600,
            title="Number of followers on various social media platforms",
        )
        fig.update_layout(
            yaxis_title="followers (absolute)",
        )
        # fig.update_xaxes(dtick="M12")
        st.plotly_chart(fig, use_container_width=True, config=download_config)


####################################################
################ PROGRESS MARKERS ##################
####################################################

with st.expander("Progress markers", expanded=True):
    team_color_dict = {
        "Campaigns": "#FF5203",
        "Policy & Research": "#FFB347",
        "Development": "#0A1172",
        "Communications": "#54C056",
        "Partnerships": "#ADD8E6",
    }
    change_color_dict = {
        "Expect to See": "#FFBF00",
        "Like to See": "#1092CF",
        "Love to See": "#238823",
    }
    path_color_dict = {
        "Shift Social Norms": "#00b188",
        "Develop Multilateral Governance Mechanisms": "#624768",
        "Develop Equity Centred Frameworks for Production Decline": "#FEF205",
    }
    boundart_partner_color_dict = {
        "Thought_Leaders": "#281c65",
        "National_Governments": "#622097",
        "Subnational_Governments": "#a0178a",
        "General_Civil_Society_Organisations": "#eb2c5d",
        "Civil_Society_Project_Partners": "#fc6840",
        "Multilateral_Organisations": "#f8c93c",
    }

    (
        intro_col_1,
        dummy,
        intro_col_2,
    ) = st.columns([1.5, 1, 0.8])
    with intro_col_1:
        st.markdown("### Outcome mapping")
        st.markdown(
            "This section shows the progress markers recorded by TI staff. You can explore the data in different ways by adjusting the settings on the right. The graphs display the progress markers and selected meta data."
        )
    with intro_col_2:
        st.markdown("##### Select filters")
        pm_year = st.multiselect(
            "Select year/s", df_pm.Year.unique(), default=df_pm.Year.unique()
        )
        pm_team = st.multiselect(
            "Select team/s", df_pm.Team.unique(), default=df_pm.Team.unique()
        )
        pm_region = st.multiselect(
            "Select region/s", df_pm.Region.unique(), default=df_pm.Region.unique()
        )
        df_pm_filtered = df_pm[
            (df_pm["Year"].isin(pm_year))
            & (df_pm["Team"].isin(pm_team))
            & (df_pm["Region"].isin(pm_region))
        ]
    st.write("\n")
    st.write("\n")

    ## total amount of progress markers by team and pathway
    pm_col_1, pm_col_2, dummy = st.columns([2, 2, 1])
    with pm_col_1:
        data = df_pm_filtered.Team.value_counts(sort=True)
        labels = data.index.tolist()
        values = data.values.tolist()
        fig = px.pie(
            df_pm_filtered,
            values=values,
            names=labels,
            color=labels,
            hole=0.8,
            # color_discrete_sequence=ti_colors,
            color_discrete_map=team_color_dict,
            title="Relative share of all recorded progress markers per team",
        )
        fig.update_layout(
            annotations=[
                dict(
                    x=0.5,
                    y=0.5,
                    text=f"n = {len(df_pm_filtered)}",
                    font=dict(size=14, color="black"),
                    showarrow=False,
                )
            ]
        )
        st.plotly_chart(fig)
    with pm_col_2:
        data = df_pm_filtered["Pathway"].value_counts(sort=True)
        labels = data.index.tolist()
        values = data.values.tolist()
        fig = px.pie(
            df_pm_filtered,
            values=values,
            names=labels,
            color=labels,
            hole=0.8,
            color_discrete_sequence=ti_colors,
            # color_discrete_map=path_color_dict,
            title="Relative share of all recorded progress markers per pathway",
        )
        # Add text in the middle of the hole
        fig.update_layout(
            annotations=[
                dict(
                    x=0.5,
                    y=0.5,
                    text=f"n = {len(df_pm_filtered)}",
                    font=dict(size=14, color="black"),
                    showarrow=False,
                )
            ],
            # legend=dict(
            #     orientation="v",  # Place the legend horizontally
            #     yanchor="bottom",
            #     y=1.0,  # Move the legend slightly below the bottom of the plot
            #     xanchor="right",
            #     x=1,
            # ),
        )
        st.plotly_chart(fig)
        st.write("\n")

    ## total amount of progress markers by level of chance and over time
    pm_col_3, dummy, pm_col_4 = st.columns([2, 1, 3])
    with pm_col_3:
        data = df_pm_filtered["Degree of Change"].value_counts(sort=True)
        labels = data.index.tolist()
        values = data.values.tolist()
        fig = px.pie(
            df_pm_filtered,
            values=values,
            names=labels,
            color=labels,
            hole=0.8,
            # color_discrete_sequence=ti_colors,
            color_discrete_map=change_color_dict,
            title="Relative share of all recorded progress markers per level of change",
        )
        fig.update_layout(
            annotations=[
                dict(
                    x=0.5,
                    y=0.5,
                    text=f"n = {len(df_pm_filtered)}",
                    font=dict(size=14, color="black"),
                    showarrow=False,
                )
            ],
            margin=dict(l=0, r=0),
        )
        st.plotly_chart(fig, use_container_width=True, config=download_config)
    with pm_col_4:
        freq = pd.crosstab(df_pm_filtered["Year"], df_pm_filtered["Degree of Change"])
        fig = px.bar(
            freq,
            barmode="stack",
            color_discrete_map=change_color_dict,
            text="value",
            width=1200,
            title="Total number of recorded progress markers per year and level of change",
        )
        fig.update_traces(marker_line_color="black", width=0.2)
        fig.update_layout(
            xaxis=dict(tickmode="array", tickvals=freq.index, title="Year"),
            yaxis=dict(title="Number of recorded progress markers"),
        )
        st.plotly_chart(fig, use_container_width=True)
        st.write("\n")

    ## total amount of progress markers by degree of change/region and boundart partner
    pm_col_5, dummy, pm_col_6 = st.columns([1, 0.2, 1])
    with pm_col_5:
        freq = pd.crosstab(
            df_pm_filtered["Degree of Change"],
            df_pm_filtered["Boundary Partner"],
        )
        fig = px.bar(
            freq,
            barmode="stack",
            color_discrete_map=boundart_partner_color_dict,
            text="value",
            width=1000,
            title="Total number of recorded progress markers per level of change and boundary partner",
        )
        fig.update_traces(marker_line_color="black", width=0.2)
        fig.update_layout(
            xaxis=dict(tickmode="array", tickvals=freq.index, title="Degree of change"),
            yaxis=dict(title="Number of recorded progress markers"),
        )
        st.plotly_chart(fig, use_container_width=True)
    with pm_col_6:
        freq = pd.crosstab(df_pm_filtered["Region"], df_pm_filtered["Boundary Partner"])
        fig = px.bar(
            freq,
            barmode="stack",
            color_discrete_map=boundart_partner_color_dict,
            text="value",
            width=1000,
            title="Total number of recorded progress markers per region and boundary partner",
        )
        fig.update_traces(marker_line_color="black", width=0.5)
        fig.update_layout(
            xaxis=dict(tickmode="array", tickvals=freq.index, title="Region"),
            yaxis=dict(title="Number of recorded progress markers"),
        )
        fig.update_xaxes(ticklabelposition="outside top")
        st.plotly_chart(fig, use_container_width=True)
        st.write("\n")
        st.write("\n")

    ## display the full dataframe
    st.markdown("#### Full progress markers dataset")
    st.dataframe(
        data=df_pm_filtered,
    )
    # st.data_editor(data=df_pm_filtered, width=None, height=None,)
    st.download_button(
        label="Download data",
        data=convert_df(df_pm_filtered),
        file_name="pm_data_{}.csv".format(datetime.today().strftime("%y-%m-%d")),
        mime="text/csv",
    )

    # progress_col_1, dummy, progress_col_2 = st.columns([3,.5,5])
    # with progress_col_1:
    # 	st.markdown("""The most progressive stakeholders are Thought Leaders (2.5) and Multilateral Organisations (2.3), who have provided knowledge, evidence, policy advice, guidance, technical assistance, capacity building, financial resources, incentives, knowledge sharing, learning, advocacy, and promotion of best practices. The least progressive stakeholder is National Governments (1.5), who have adopted new policies and regulations, allocated resources and funding, established coordination mechanisms and partnerships, and participated in regional and global forums. The other stakeholders (Subnational Governments, Business Sector, and Civil Society Networks) have achieved a moderate to high level of progress (1.8 to 2.1).""")
    # 	with progress_col_2:
    # 	# Define the variables and their values
    # 		variables = ['National Governments', 'Multilateral Organisations', 'Subnational Governments', 'Business Sector','Thought Leaders', 'Civil Society Networks', ]
    # 		values = [1.75, 1.33, 2.60, 1.13, 2.39, 1.50,]

    # 		# Create the barpolar chart
    # 		fig = go.Figure()
    # 		colors = ["#FF5203", "#FFB347","#0A1172", "#ADD8E6", "#FFD700", "#6A5ACD",]
    # 		for var, val, cols in zip(variables, values, colors):
    # 			fig.add_trace(go.Barpolar(
    # 				r=[val],
    # 				theta=[var],
    # 				name=var,
    # 				marker_color=cols,#['rgba(256,0,0,{})'.format(val/3)],  # Change color intensity based on value
    # 				text=[str(val)],  # Add value as text

    # 				))

    # 		# Add annotations
    # 		fig.add_annotation(x=.5, y=.5, text="No progress", showarrow=False)
    # 		fig.add_annotation(x=.9, y=.5, text="Love to see", showarrow=False)

    # 		# Update the layout
    # 		fig.update_layout(
    # 				polar=dict(
    # 					radialaxis=dict(
    # 						visible=True,
    # 						range=[0, 3]
    # 					),
    # 					angularaxis=dict(
    # 						direction="clockwise",
    # 						rotation=90  # Rotate chart by 90 degrees counter-clockwise
    # 					)
    # 				),
    #     	        margin=dict(l=20, r=20, t=15, b=20),
    # 				showlegend=False,
    # 				width=500,
    # 				height=500
    # 			)
    # 		# Display the figure with streamlit
    # 		st.plotly_chart(fig, use_container_width=True)
