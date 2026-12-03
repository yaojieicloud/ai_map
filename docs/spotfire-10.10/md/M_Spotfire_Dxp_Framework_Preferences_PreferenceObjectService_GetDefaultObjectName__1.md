# PreferenceObjectServiceGetDefaultObjectNameT Method

| PreferenceObjectServiceGetDefaultObjectNameT Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the name of the default[PreferenceObjectT](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)(user, group, or application default) for the class defined bypreferenceClassName.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PreferenceObjectService Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)