# PreferenceObjectServiceExists Method

| PreferenceObjectServiceExists Method | Spotfire 15.1 API Reference |
| --- | --- |
Checks whether or not a preference object exists.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool Exists( PreferenceObjectIdentifier objectId )
```

##### Parameters
objectIdType:[Spotfire.Dxp.Framework.PreferencesPreferenceObjectIdentifier](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectIdentifier.md)The identification of the preference object to query.
##### Return Value
Type:Booleantrueif the object exists; otherwisefalse.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | IfobjectIdisnull. |
| ArgumentException | If the preference class given inobjectIddoesn't exist. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PreferenceObjectService Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)