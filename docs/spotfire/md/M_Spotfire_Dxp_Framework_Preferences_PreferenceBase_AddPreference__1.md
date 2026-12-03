# PreferenceBaseAddPreferenceT Method

| PreferenceBaseAddPreferenceT Method | Spotfire 15.1 API Reference |
| --- | --- |
Call this method (in the constructor of your

            concrete preference class implementation) to add a new property

            to your preference class.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PreferenceBase Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)