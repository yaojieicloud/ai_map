# PreferencePropertyBase Class

| PreferencePropertyBase Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Base class for a preference property. 

            For more information, refer to[PreferencePropertyT](T_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1.md).
## Inheritance Hierarchy

---
SystemObjectDedicatedThreadAccessibleSpotfire.Dxp.Framework.PreferencesPreferencePropertyBase[Spotfire.Dxp.Framework.PreferencesPreferencePropertyT](T_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1.md)Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class PreferencePropertyBase : DedicatedThreadAccessible
```

The PreferencePropertyBase type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Name](P_Spotfire_Dxp_Framework_Preferences_PreferencePropertyBase_Name.md) | Gets the name of this property. |
|   | [Usage](P_Spotfire_Dxp_Framework_Preferences_PreferencePropertyBase_Usage.md) | Gets the usage of the property. |
|   | [ValueType](P_Spotfire_Dxp_Framework_Preferences_PreferencePropertyBase_ValueType.md) | Gets the type of the value of this property. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [Reset](M_Spotfire_Dxp_Framework_Preferences_PreferencePropertyBase_Reset.md) | Resets any value that may explicitly have been given to this property on a user level basis through a call to Value. The effect of resetting a property is that when the Value of it is queried, either the group value or the default value will be returned. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [UndoChanges](M_Spotfire_Dxp_Framework_Preferences_PreferencePropertyBase_UndoChanges.md) | Undoes any changes that may have been to the value of this property since it was last saved. |
Top
## Remarks

---
It is not possible to extend this class through inheritance. Instead,

            use the class[PreferencePropertyT](T_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1.md).
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)[Spotfire.Dxp.Framework.PreferencesPreferencePropertyT](T_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1.md)