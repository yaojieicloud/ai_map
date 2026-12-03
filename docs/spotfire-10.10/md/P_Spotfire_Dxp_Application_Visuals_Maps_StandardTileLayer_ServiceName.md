# StandardTileLayerServiceName Property

| StandardTileLayerServiceName Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the name of the map service to use, for example "Basic map" or "Roads".

            If the service is not found, the map layer is still valid except there will be a visualization issue

            and no map tiles will be displayed.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[StandardTileLayer Class](T_Spotfire_Dxp_Application_Visuals_Maps_StandardTileLayer.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)