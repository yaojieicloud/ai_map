# VisualCollectionAddDuplicate Method

| VisualCollectionAddDuplicate Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a duplicate of the specified[Visual](T_Spotfire_Dxp_Application_Visual.md)and adds it to the collection.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public Visual AddDuplicate( Visual visual )
```

##### Parameters
visualType:[Spotfire.Dxp.ApplicationVisual](T_Spotfire_Dxp_Application_Visual.md)The[Visual](T_Spotfire_Dxp_Application_Visual.md)to duplicate. It must be attached to the document.
##### Return Value
Type:[Visual](T_Spotfire_Dxp_Application_Visual.md)The duplicate[Visual](T_Spotfire_Dxp_Application_Visual.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifvisualisnull. |
| ArgumentException | Ifvisualis not attached to the document. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[VisualCollection Class](T_Spotfire_Dxp_Application_VisualCollection.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)