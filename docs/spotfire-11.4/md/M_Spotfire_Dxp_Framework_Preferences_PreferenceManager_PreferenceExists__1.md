# PreferenceManagerPreferenceExistsT Method

| PreferenceManagerPreferenceExistsT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Determines whether or not a preferences of typeTexists,

            that is, has been registered with the framework.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool PreferenceExists<T>() where T : PreferenceBase
```

##### Type Parameters
T
##### Return Value
Type:Booleantrueif a preference of typeTexists, otherwisefalse.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PreferenceManager Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceManager.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)