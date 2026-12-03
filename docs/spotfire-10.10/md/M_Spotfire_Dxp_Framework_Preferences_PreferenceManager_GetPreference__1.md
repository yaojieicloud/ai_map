# PreferenceManagerGetPreferenceT Method

| PreferenceManagerGetPreferenceT Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets a preference that has been registered with the

            framework. Note that a preference must always have been 

            registered during the initialization phase of an

            add-in for it to be returned by this method.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public T GetPreference<T>() where T : PreferenceBase
```

##### Type Parameters
TThe type of the preference class which must be

            a[PreferenceBase](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md).
##### Return Value
Type:TThe instance of the preference class corresponding toT.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If the preference cannot be found, that is, it is not registered. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PreferenceManager Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceManager.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)