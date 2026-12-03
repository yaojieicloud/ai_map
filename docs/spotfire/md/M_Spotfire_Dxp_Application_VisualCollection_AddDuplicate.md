# VisualCollectionAddDuplicate Method

| VisualCollectionAddDuplicate Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a duplicate of the specified[Visual](T_Spotfire_Dxp_Application_Visual.md)and adds it to the collection.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[VisualCollection Class](T_Spotfire_Dxp_Application_VisualCollection.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)