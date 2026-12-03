# PreferenceObjectT Constructor

| PreferenceObjectT Constructor | Spotfire 15.1 API Reference |
| --- | --- |
Creates a new instance of type[PreferenceObjectT](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)givenvalue.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public PreferenceObject( PreferenceObjectIdentifier id, T value )
```

##### Parameters
idType:[Spotfire.Dxp.Framework.PreferencesPreferenceObjectIdentifier](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectIdentifier.md)The identifier of the object.valueType:[T](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)The value to set for the object.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| NotSupportedException | IfTdoes not support being serialized. |
| ArgumentNullException | Ifvalueis null. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PreferenceObjectT Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)