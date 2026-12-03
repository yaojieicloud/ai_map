# PreferenceObjectServiceGetObjectT Method

| PreferenceObjectServiceGetObjectT Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets one specific[PreferenceObjectT](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)with the identity 

            defined byobjectId. The retrieval is performed

            according to the following sets of rules:

            

            If the requested preference object is found, return it.Else, if there is a user defined default object, return it.Else, if there is a group level defined default object, 

            return it. If the user is a member of more than one group, an 

            individual group order determines which default preference object 

            to use.

            Else, if there is an application default object, return it.Else, throw exception.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public PreferenceObject<T> GetObject<T>( PreferenceObjectIdentifier objectId )
```

##### Parameters
objectIdType:[Spotfire.Dxp.Framework.PreferencesPreferenceObjectIdentifier](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectIdentifier.md)The id of the object to be returned.
##### Type Parameters
T
##### Return Value
Type:[PreferenceObject](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)TThe preference object identified byobjectId. 

            If no object matches the id, a default object defined for the 

            preference class is returned.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | IfobjectIdisnull. |
| ArgumentException | If T is of wrong type (differs from the type that has previously been registered with the given id), if the preference class is not defined, or if no object to return was found (including a default object). |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PreferenceObjectService Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)