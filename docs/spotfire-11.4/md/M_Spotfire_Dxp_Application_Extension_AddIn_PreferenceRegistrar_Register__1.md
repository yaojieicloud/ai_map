# AddInPreferenceRegistrarRegisterT Method

| AddInPreferenceRegistrarRegisterT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Registers a custom preference with the preference framework.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Register<T>() where T : new(), CustomPreference
```

##### Type Parameters
TThe custom preference type.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddInPreferenceRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_PreferenceRegistrar.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)