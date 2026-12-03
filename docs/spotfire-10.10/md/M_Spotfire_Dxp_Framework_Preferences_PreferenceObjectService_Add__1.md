# PreferenceObjectServiceAddT Method

| PreferenceObjectServiceAddT Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a[PreferenceObjectT](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)to the current user's 

            personal defined set of objects. The added object will be stored

            locally until synchronized with the server, which occurs immediately

            if the application is connected to the server, or at the next login

            if it is not.
Note that the preference object being added must be globally unique identified by its class and its name. If an object with the same name already has been added, the object is only added to the local cache and never synchronized with the server.
Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void Add<T>( PreferenceObject<T> preferenceObject )
```

##### Parameters
preferenceObjectType:[Spotfire.Dxp.Framework.PreferencesPreferenceObject](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)TThe preference object to add. This object may not be null or an

            exeption is thrown.
##### Type Parameters
TThe type of the preference value for this preference object. The

            type must be serializable.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | IfpreferenceObjectisnull. |
| ArgumentException | If a[PreferenceObjectT](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)with the same Id already has been added, or if T is incorrect, for example it does not comply with the type that has previously been registered with the default preference object. |
| InvalidOperationException | If thepreferenceObjectis marked as a default object but a default object already exists either at application level or at user level. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PreferenceObjectService Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)