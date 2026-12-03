# PreferenceObjectServiceGetObjectsT Method

| PreferenceObjectServiceGetObjectsT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets all preference objects of a specified class defined byclassName.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PreferenceObjectService Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)