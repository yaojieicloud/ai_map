# PreferenceManagerGetPreferenceT Method

| PreferenceManagerGetPreferenceT Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets a preference that has been registered with the

            framework. Note that a preference must always have been 

            registered during the initialization phase of an

            add-in for it to be returned by this method.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PreferenceManager Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceManager.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)