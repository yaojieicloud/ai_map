# MapChartLayerCollectionRemove Method

| MapChartLayerCollectionRemove Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Removes the first occurrence of the specified layer from this instance.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool Remove( MapChartLayer item )
```

##### Parameters
itemType:[Spotfire.Dxp.Application.Visuals.MapsMapChartLayer](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer.md)The item to remove.
##### Return Value
Type:Booleantrue ifitemwas removed;

            otherwise, false. This method also returns false ifitemis not found.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown ifitemisnull. |
| ArgumentException | Thrown ifitemis not contained in this collection. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[MapChartLayerCollection Class](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayerCollection.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)