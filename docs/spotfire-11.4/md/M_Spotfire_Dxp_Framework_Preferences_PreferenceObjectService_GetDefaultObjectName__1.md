# PreferenceObjectServiceGetDefaultObjectNameT Method

| PreferenceObjectServiceGetDefaultObjectNameT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the name of the default[PreferenceObjectT](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)(user, group, or application default) for the class defined bypreferenceClassName.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PreferenceObjectService Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)