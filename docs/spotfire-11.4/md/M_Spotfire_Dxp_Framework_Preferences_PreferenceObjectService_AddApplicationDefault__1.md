# PreferenceObjectServiceAddApplicationDefaultT Method

| PreferenceObjectServiceAddApplicationDefaultT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a[PreferenceObjectT](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)as the application default 

            preference object.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void AddApplicationDefault<T>( PreferenceObject<T> preferenceObject )
```

##### Parameters
preferenceObjectType:[Spotfire.Dxp.Framework.PreferencesPreferenceObject](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)TThe preference object to add.
##### Type Parameters
TThe type of the preference value for this

            preference object.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | IfpreferenceObjectisnull. |
| ArgumentException | If T is of wrong type, that is, does not match the type of objects previously registered. |
| InvalidOperationException | If an object already is marked as application default. |

## Remarks

---
A preference object added through a call to this method will be 

            marked as the default object for the class to which it belongs and 

            returned from query methods such as[GetObjectT(PreferenceObjectIdentifier)](M_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService_GetObject__1.md)in 

            cases where no match can be found. The default object is also marked 

            as read only and can therefore not be deleted or have its value 

            changed through the interface of this class. In addition default 

            objects are never persisted, for example stored on the local computer or be 

            on the server.
A default object is typically registered with this class during the initialization phase of application add-ins.

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PreferenceObjectService Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)