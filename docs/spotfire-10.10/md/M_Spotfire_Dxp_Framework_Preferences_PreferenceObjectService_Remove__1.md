# PreferenceObjectServiceRemoveT Method

| PreferenceObjectServiceRemoveT Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Removes a preference object from the current users own defined set

            of objects.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PreferenceObjectService Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)