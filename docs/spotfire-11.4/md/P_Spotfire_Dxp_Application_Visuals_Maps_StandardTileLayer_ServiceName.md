# StandardTileLayerServiceName Property

| StandardTileLayerServiceName Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the name of the map service to use, for example "Basic map" or "Roads".

            If the service is not found, the map layer is still valid except there will be a visualization issue

            and no map tiles will be displayed.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public string ServiceName { get; set; }
```

##### Property Value
Type:Stringnullor empty string means "Automatic" (use default service). Other values select a specific service.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[StandardTileLayer Class](T_Spotfire_Dxp_Application_Visuals_Maps_StandardTileLayer.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)