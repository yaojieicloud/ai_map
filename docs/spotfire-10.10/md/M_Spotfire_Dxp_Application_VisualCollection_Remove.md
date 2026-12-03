# VisualCollectionRemove Method

| VisualCollectionRemove Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Removes the specified[Visual](T_Spotfire_Dxp_Application_Visual.md).Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool Remove( Visual visual )
```

##### Parameters
visualType:[Spotfire.Dxp.ApplicationVisual](T_Spotfire_Dxp_Application_Visual.md)The[Visual](T_Spotfire_Dxp_Application_Visual.md)to remove.
##### Return Value
Type:Booleantrueis successful, otherwisefalse.
## Remarks

---
Removingnullor a[Visual](T_Spotfire_Dxp_Application_Visual.md)not in the

            collection results infalsebut no exception.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[VisualCollection Class](T_Spotfire_Dxp_Application_VisualCollection.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)