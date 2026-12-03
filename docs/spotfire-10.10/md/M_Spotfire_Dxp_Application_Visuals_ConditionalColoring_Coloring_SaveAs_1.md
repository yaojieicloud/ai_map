# ColoringSaveAs Method (Stream)

| ColoringSaveAs Method (Stream) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Saves the[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)to a stream.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void SaveAs( Stream stream )
```

##### Parameters
streamType:System.IOStreamThe stream to write to.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| SerializationException | If the serialization to the stream failed. |
| ArgumentNullException | If the stream is null. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Coloring Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)SaveAs Overload[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)[ColoringTemplateCollectionAddFromStream(Stream)](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection_AddFromStream.md)