# PreferenceObjectServiceGetObjectsT Method

| PreferenceObjectServiceGetObjectsT Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets all preference objects of a specified class defined byclassName.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ReadOnlyCollection<PreferenceObject<T>> GetObjects<T>( string className )
```

##### Parameters
classNameType:SystemStringThe name of the preference class for which all objects will be fetched.
##### Type Parameters
T
##### Return Value
Type:ReadOnlyCollection[PreferenceObject](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)TAll preference objects for the given class.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | IfclassNameis null, is an empty string, if the preference class is not defined, or if T is of wrong type (that is, does not match the type that the class was registered with). |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PreferenceObjectService Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)