# PreferencePropertyTValue Property

| PreferencePropertyTValue Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the value of the property.

            A get request to this property will return the overridden value of a

            preference property. That is, if the user has overridden the value

            inherited from the user group, that inherited value is returned.

            Otherwise, the group value is returned. The same way, group values

            may override the values inherited from parent groups. If no value

            can be found, neither at the group level nor at the user level, 

            a default value is returned. The default value is passed to the  

            constructors of this class, either as a value or a[PreferencePropertyTDefaultValueCalculatorCallback](T_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1_DefaultValueCalculatorCallback.md). If no default value 

            exists,nullis returned for reference types, and0is returned for value types.
Setting the property will only affect the user level value and override the inherited group value (if such exists).

After setting or resetting the value of a preference property, Save() must be called on the owning preference to cause the property to be persisted.
Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public T Value { get; set; }
```

##### Property Value
Type:[T](T_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If the value exceeds the minimum or maximum values defined when this property was initialized. |

## Remarks

---
If the value type of this property implementsIComparableand minimum and maximum values were 

            defined for this property when it was created, a check will 

            be performed against these values.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PreferencePropertyT Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)[PreferenceBaseSave](M_Spotfire_Dxp_Framework_Preferences_PreferenceBase_Save.md)