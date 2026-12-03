# VisualCollectionRemove Method

| VisualCollectionRemove Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Removes the specified[Visual](T_Spotfire_Dxp_Application_Visual.md).Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VisualCollection Class](T_Spotfire_Dxp_Application_VisualCollection.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)