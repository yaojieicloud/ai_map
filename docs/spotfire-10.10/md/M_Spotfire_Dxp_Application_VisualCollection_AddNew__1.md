# VisualCollectionAddNewT Method

| VisualCollectionAddNewT Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a new visual of the specified type.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[VisualCollection Class](T_Spotfire_Dxp_Application_VisualCollection.md)AddNew Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)