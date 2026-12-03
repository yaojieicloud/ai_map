# ColoringSaveAs Method (Stream)

| ColoringSaveAs Method (Stream) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Saves the[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)to a stream.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Coloring Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)SaveAs Overload[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)[ColoringTemplateCollectionAddFromStream(Stream)](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection_AddFromStream.md)