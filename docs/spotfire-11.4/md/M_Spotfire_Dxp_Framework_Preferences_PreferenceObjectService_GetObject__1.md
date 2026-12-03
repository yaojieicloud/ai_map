# PreferenceObjectServiceGetObjectT Method

| PreferenceObjectServiceGetObjectT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets one specific[PreferenceObjectT](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)with the identity 

            defined byobjectId. The retrieval is performed

            according to the following sets of rules:

            

            If the requested preference object is found, return it.Else, if there is a user defined default object, return it.Else, if there is a group level defined default object, 

            return it. If the user is a member of more than one group, an 

            individual group order determines which default preference object 

            to use.

            Else, if there is an application default object, return it.Else, throw exception.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PreferenceObjectService Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)