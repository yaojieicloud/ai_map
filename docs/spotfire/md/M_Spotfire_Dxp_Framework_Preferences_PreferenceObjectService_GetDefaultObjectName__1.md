# PreferenceObjectServiceGetDefaultObjectNameT Method

| PreferenceObjectServiceGetDefaultObjectNameT Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the name of the default[PreferenceObjectT](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)(user, group, or application default) for the class defined bypreferenceClassName.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public string GetDefaultObjectName<T>( string preferenceClassName )
```

##### Parameters
preferenceClassNameType:SystemStringThe Name of the Preference Class to look-up.
##### Type Parameters
T
##### Return Value
Type:StringThe Name of a default object if found, otherwise an empty string.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PreferenceObjectService Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)