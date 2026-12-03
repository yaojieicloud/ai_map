# ColoringTemplateCollectionAddFromStream Method

| ColoringTemplateCollectionAddFromStream Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)to this collection by reading from the given stream. The content of the stream

            must be a dxpcolor file.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColoringTemplateCollection Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)