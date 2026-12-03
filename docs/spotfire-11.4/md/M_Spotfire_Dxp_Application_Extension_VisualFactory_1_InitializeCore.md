# VisualFactoryTInitializeCore Method

| VisualFactoryTInitializeCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to initialize the visual.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VisualFactoryT Class](T_Spotfire_Dxp_Application_Extension_VisualFactory_1.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)