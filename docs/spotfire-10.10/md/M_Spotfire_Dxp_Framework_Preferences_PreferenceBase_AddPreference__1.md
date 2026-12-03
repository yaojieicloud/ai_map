# PreferenceBaseAddPreferenceT Method

| PreferenceBaseAddPreferenceT Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Call this method (in the constructor of your

            concrete preference class implementation) to add a new property

            to your preference class.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected PreferenceProperty<T> AddPreference<T>( PreferenceProperty<T> property )
```

##### Parameters
propertyType:[Spotfire.Dxp.Framework.PreferencesPreferenceProperty](T_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1.md)TThe preference property to add.
##### Type Parameters
T
##### Return Value
Type:[PreferenceProperty](T_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1.md)TThe property that was added. Use the return value of this method to 

            assign a local variable.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifpropertyisnull. |
| InvalidOperationException | If a property with the same name aspropertyalready has been added to this preference. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PreferenceBase Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)