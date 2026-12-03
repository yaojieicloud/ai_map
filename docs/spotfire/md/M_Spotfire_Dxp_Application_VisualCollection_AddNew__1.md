# VisualCollectionAddNewT Method

| VisualCollectionAddNewT Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a new visual of the specified type.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public T AddNew<T>() where T : VisualContent
```

##### Type Parameters
T
##### Return Value
Type:TThe newly created content.
## Examples

---
The following example snippet shows how to add a bar chart to a visual collection.C#
```csharp
BarChart chart = page.Visuals.AddNew<BarChart>();
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[VisualCollection Class](T_Spotfire_Dxp_Application_VisualCollection.md)AddNew Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)