# PreferencePropertyT Constructor (String, String, PreferencePersistenceScope, PreferenceUsage, PreferencePropertyTDefaultValueCalculatorCallback, T, T)

| PreferencePropertyT Constructor (String, String, PreferencePersistenceScope, PreferenceUsage, PreferencePropertyTDefaultValueCalculatorCallback, T, T) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of type[PreferencePropertyT](T_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1.md).Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PreferencePropertyT Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1.md)PreferencePropertyT Overload[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)