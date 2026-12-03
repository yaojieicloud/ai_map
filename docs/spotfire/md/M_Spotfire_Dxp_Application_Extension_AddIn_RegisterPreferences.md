# AddInRegisterPreferences Method

| AddInRegisterPreferences Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to register custom preferences with the

            application.

            For each new type of preference, a[CustomPreference](T_Spotfire_Dxp_Application_Extension_CustomPreference.md)is registered

            with the[AddInPreferenceRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_PreferenceRegistrar.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual void RegisterPreferences( AddInPreferenceRegistrar registrar )
```

##### Parameters
registrarType:[Spotfire.Dxp.Application.ExtensionAddInPreferenceRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_PreferenceRegistrar.md)Object responsible for registering new preferences.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)