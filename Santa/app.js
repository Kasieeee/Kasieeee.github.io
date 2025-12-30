Cesium.Ion.defaultAccessToken = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJqdGkiOiJkODU5ZmE1Ni1mZmRkLTRiYzktOGVlZS05NDM4NTljMGJhMjgiLCJpZCI6MzczMzA5LCJpYXQiOjE3NjY5NjAyOTZ9.hbRftLpCNTKxBasK4TAiRKUVDH9Jlw7kBVcISEqiJpI";
const viewer = new Cesium.Viewer("cesiumContainer", {
  terrainProvider: Cesium.createWorldTerrain()
});

fetch("route.json")
  .then(response => response.json())
  .then(data => {
    const positions = data.route.map(city =>
      Cesium.Cartesian3.fromDegrees(city.longitude, city.latitude)
    );

    // Draw route
    viewer.entities.add({
      polyline: {
        positions: positions,
        width: 3,
        material: Cesium.Color.RED
      }
    });

    // Add city markers
    data.route.forEach(city => {
      viewer.entities.add({
        position: Cesium.Cartesian3.fromDegrees(city.longitude, city.latitude),
        point: { pixelSize: 6, color: Cesium.Color.GOLD },
        label: {
          text: city.city,
          font: "12px sans-serif",
          pixelOffset: new Cesium.Cartesian2(0, -15)
        }
      });
    });

    viewer.zoomTo(viewer.entities);
  });
