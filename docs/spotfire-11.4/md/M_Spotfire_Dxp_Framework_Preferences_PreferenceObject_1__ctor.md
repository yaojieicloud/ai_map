# PreferenceObjectT Constructor

| PreferenceObjectT Constructor | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a new instance of type[PreferenceObjectT](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)givenvalue.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PreferenceObjectT Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)