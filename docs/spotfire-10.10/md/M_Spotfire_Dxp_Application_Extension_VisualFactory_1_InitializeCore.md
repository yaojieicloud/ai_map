# VisualFactoryTInitializeCore Method

| VisualFactoryTInitializeCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to initialize the visual.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected virtual void InitializeCore( T visual )
```

##### Parameters
visualType:[T](T_Spotfire_Dxp_Application_Extension_VisualFactory_1.md)The visual.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifvisualis null. |

## Remarks

---
This is the place to set properties such as Title etc.

            Data-dependent properties should be set by overriding[AutoConfigureCore(T)](M_Spotfire_Dxp_Application_Extension_VisualFactory_1_AutoConfigureCore.md).

            The default implementation sets the[Title](P_Spotfire_Dxp_Application_Visual_Title.md)property toDisplayName.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[VisualFactoryT Class](T_Spotfire_Dxp_Application_Extension_VisualFactory_1.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)