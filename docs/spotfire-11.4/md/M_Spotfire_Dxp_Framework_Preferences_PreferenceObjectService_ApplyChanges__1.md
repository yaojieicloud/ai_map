# PreferenceObjectServiceApplyChangesT Method

| PreferenceObjectServiceApplyChangesT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Applies changes made to a[PreferenceObjectT](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)in the 

            current users own defined set of preference objects. 

            Note that this call requires the object to have previously been

            added to the user's preferences.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PreferenceObjectService Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)