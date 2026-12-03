# PreferenceObjectServiceRemoveT Method

| PreferenceObjectServiceRemoveT Method | Spotfire 15.1 API Reference |
| --- | --- |
Removes a preference object from the current users own defined set

            of objects.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool Remove<T>( PreferenceObject<T> preferenceObject )
```

##### Parameters
preferenceObjectType:[Spotfire.Dxp.Framework.PreferencesPreferenceObject](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)TThe preference object to remove.
##### Type Parameters
T
##### Return Value
Type:Booleantrueif the object was found and removed;

            otherwisefalse.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | IfpreferenceObjectisnull. |
| NotSupportedException | If the preference object is readonly, that is, the object doesn't belong to the users own defined set of objects. |
| ArgumentException | If the preference class given inpreferenceObjectdoesn't exist. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PreferenceObjectService Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)