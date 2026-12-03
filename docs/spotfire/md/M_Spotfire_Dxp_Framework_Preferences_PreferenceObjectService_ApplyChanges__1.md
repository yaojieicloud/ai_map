# PreferenceObjectServiceApplyChangesT Method

| PreferenceObjectServiceApplyChangesT Method | Spotfire 15.1 API Reference |
| --- | --- |
Applies changes made to a[PreferenceObjectT](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)in the 

            current users own defined set of preference objects. 

            Note that this call requires the object to have previously been

            added to the user's preferences.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void ApplyChanges<T>( PreferenceObject<T> preferenceObject )
```

##### Parameters
preferenceObjectType:[Spotfire.Dxp.Framework.PreferencesPreferenceObject](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)TThe preference object to apply changes to.
##### Type Parameters
T
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | IfpreferenceObjectisnull. |
| NotSupportedException | IfpreferenceObjectis read-only or a default preference object. |
| ArgumentException | IfpreferenceObjecthas not previously been registered with the[PreferenceObjectService](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService.md). |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PreferenceObjectService Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)