# VisualCollectionAddNewT Method

| VisualCollectionAddNewT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a new visual of the specified type.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VisualCollection Class](T_Spotfire_Dxp_Application_VisualCollection.md)AddNew Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)