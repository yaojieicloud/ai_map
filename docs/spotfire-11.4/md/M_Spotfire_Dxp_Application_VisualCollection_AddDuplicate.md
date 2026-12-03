# VisualCollectionAddDuplicate Method

| VisualCollectionAddDuplicate Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a duplicate of the specified[Visual](T_Spotfire_Dxp_Application_Visual.md)and adds it to the collection.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VisualCollection Class](T_Spotfire_Dxp_Application_VisualCollection.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)