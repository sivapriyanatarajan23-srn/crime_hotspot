import folium
import webbrowser
import os

file_path = os.path.abspath("crime_hotspot_map.html")
webbrowser.open("file://" + file_path)
def generate_map(df, output_path, user_location=None, result=None):

    import folium

    m = folium.Map(location=user_location, zoom_start=13)

    # COLOR BASED ON RISK
    for _, row in df.iterrows():

        if row["crime_type"] in ["Robbery", "Assault", "Murder"]:
            color = "red"
            risk = "HIGH RISK"
        else:
            color = "green"
            risk = "LOW RISK"

        folium.CircleMarker(
            location=[row["latitude"], row["longitude"]],
            radius=7,
            color=color,
            fill=True,
            fill_opacity=0.7,
            popup=f"""
            <b>District:</b> {row['district']}<br>
            <b>Crime:</b> {row['crime_type']}<br>
            <b>Risk:</b> {risk}
            """
        ).add_to(m)

    # USER LOCATION MARKER
    folium.Marker(
        location=user_location,
        popup=f"<b>Your Location</b><br>Status: {result}",
        icon=folium.Icon(color="blue", icon="info-sign")
    ).add_to(m)

    # SAFE/UNSAFE CIRCLE
    folium.Circle(
        radius=1000,
        location=user_location,
        color="red" if result == "UNSAFE" else "green",
        fill=True,
        fill_opacity=0.2
    ).add_to(m)

    m.save(output_path)
    print("🗺️ Map generated:", output_path)