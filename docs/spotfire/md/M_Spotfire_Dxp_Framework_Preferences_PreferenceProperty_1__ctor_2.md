# PreferencePropertyT Constructor (String, String, PreferencePersistenceScope, PreferenceUsage, PreferencePropertyTDefaultValueCalculatorCallback, T, T)

| PreferencePropertyT Constructor (String, String, PreferencePersistenceScope, PreferenceUsage, PreferencePropertyTDefaultValueCalculatorCallback, T, T) | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of type[PreferencePropertyT](T_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1.md).Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public PreferenceProperty( string name, string version, PreferencePersistenceScope persistenceScope, PreferenceUsage usage, PreferencePropertyTDefaultValueCalculatorCallback defaultValueCalculator, T minimum, T maximum )
```

##### Parameters
nameType:SystemStringThe name of the property.versionType:SystemStringA version number for the property, for example"1.0". If the data 

            type of the property changes, or any other change that will cause 

            the deserialization of the persisted property value to fail is 

            inflicted upon the property, the version number must be increased.persistenceScopeType:[Spotfire.Dxp.Framework.PreferencesPreferencePersistenceScope](T_Spotfire_Dxp_Framework_Preferences_PreferencePersistenceScope.md)Defines if the preference should be persisted locally or on server.usageType:[Spotfire.Dxp.Framework.PreferencesPreferenceUsage](T_Spotfire_Dxp_Framework_Preferences_PreferenceUsage.md)The usage of the property, for example if it is possible to set user group 

            values for the property.defaultValueCalculatorType:[Spotfire.Dxp.Framework.PreferencesPreferencePropertyTDefaultValueCalculatorCallback](T_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1_DefaultValueCalculatorCallback.md)A delegate that provides the default value of the property.minimumType:[T](T_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1.md)Minimum value allowed for the property. The value of the property

            will be validated to this minimum when it is set.maximumType:[T](T_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1.md)Maximum value allowed for the property. The value of the property

            will be validated to this minimum when it is set.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | If either of the parametersname,version, ordefaultValueCalculatorisnull. |
| ArgumentException | If either of the parametersnameorversionis an empty string. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PreferencePropertyT Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1.md)PreferencePropertyT Overload[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)