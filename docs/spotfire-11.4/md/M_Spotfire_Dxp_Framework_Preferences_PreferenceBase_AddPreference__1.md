# PreferenceBaseAddPreferenceT Method

| PreferenceBaseAddPreferenceT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Call this method (in the constructor of your

            concrete preference class implementation) to add a new property

            to your preference class.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PreferenceBase Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)