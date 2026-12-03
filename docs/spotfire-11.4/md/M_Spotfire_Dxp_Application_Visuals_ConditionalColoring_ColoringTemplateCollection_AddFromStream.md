# ColoringTemplateCollectionAddFromStream Method

| ColoringTemplateCollectionAddFromStream Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)to this collection by reading from the given stream. The content of the stream

            must be a dxpcolor file.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public Coloring AddFromStream( Stream stream )
```

##### Parameters
streamType:System.IOStreamThe stream to read from.
##### Return Value
Type:[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)The added[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| SerializationException | If the creation of the Coloring from the stream failed. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColoringTemplateCollection Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)