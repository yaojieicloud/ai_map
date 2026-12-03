# PreferencePropertyT Class

| PreferencePropertyT Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
One or more preference properties constitute a preference implemented as

            a type extending[PreferenceBase](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md). Each preference 

            property is identified by a name and theCategoryandSubCategoryof the preference that it 

            is contained in.
The value of a preference property is decided through inheritance, where user values always have precedence before group values, that is, a user can override that value of a property inherited from a group. The same way, a group can override the value of a parent group. In addition, the preference property may have a default values which is returned when neither parent group(s) nor the user has defined a value for the property.

Each property is also associated with a version number. This version number must always be increased if the property is changed from the prior version such that the new version cannot be interpreted by older version through the default behavior of the .Net serialization framework. For instance, if the type T is changed from String to Int32, the version number should be increased. The version number should also be increased if properties are added to or removed from T.

## Inheritance Hierarchy

---
SystemObjectDedicatedThreadAccessible[Spotfire.Dxp.Framework.PreferencesPreferencePropertyBase](T_Spotfire_Dxp_Framework_Preferences_PreferencePropertyBase.md)Spotfire.Dxp.Framework.PreferencesPreferencePropertyTNamespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class PreferenceProperty<T> : PreferencePropertyBase
```

##### Type Parameters
TThe value type of this property. Note that it is highly recommended for

            this type to be immutable, that is, it should not be possible to make 

            changes to the internal state of object of the type. If the type is

            not immutable, internal changes in object must be manually reported to

            the framework through calls to[OnValueChanged](M_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1_OnValueChanged.md).
Since the property is persisted using serialization, it is required of type T to be serializable. If T is a custom type, it must have a PersistenceVersion attribute.

The PreferencePropertyT type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [PreferencePropertyT(String, String, PreferencePersistenceScope, PreferenceUsage)](M_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1__ctor.md) | Initializes a new instance of type PreferencePropertyT. |
|   | [PreferencePropertyT(String, String, PreferencePersistenceScope, PreferenceUsage, PreferencePropertyTDefaultValueCalculatorCallback)](M_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1__ctor_1.md) | Initializes a new instance of type PreferencePropertyT. |
|   | [PreferencePropertyT(String, String, PreferencePersistenceScope, PreferenceUsage, T)](M_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1__ctor_3.md) | Initializes a new instance of type PreferencePropertyT. |
|   | [PreferencePropertyT(String, String, PreferencePersistenceScope, PreferenceUsage, T, T)](M_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1__ctor_4.md) | Initializes a new instance of type PreferencePropertyT. |
|   | [PreferencePropertyT(String, String, PreferencePersistenceScope, PreferenceUsage, PreferencePropertyTDefaultValueCalculatorCallback, T, T)](M_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1__ctor_2.md) | Initializes a new instance of type PreferencePropertyT. |
|   | [PreferencePropertyT(String, String, PreferencePersistenceScope, PreferenceUsage, T, T, T)](M_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1__ctor_5.md) | Initializes a new instance of type PreferencePropertyT. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Name](P_Spotfire_Dxp_Framework_Preferences_PreferencePropertyBase_Name.md) | Gets the name of this property.(Inherited from[PreferencePropertyBase](T_Spotfire_Dxp_Framework_Preferences_PreferencePropertyBase.md).) |
|   | [Usage](P_Spotfire_Dxp_Framework_Preferences_PreferencePropertyBase_Usage.md) | Gets the usage of the property.(Inherited from[PreferencePropertyBase](T_Spotfire_Dxp_Framework_Preferences_PreferencePropertyBase.md).) |
|   | [Value](P_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1_Value.md) | Gets or sets the value of the property. A get request to this property will return the overridden value of a preference property. That is, if the user has overridden the value inherited from the user group, that inherited value is returned. Otherwise, the group value is returned. The same way, group values may override the values inherited from parent groups. If no value can be found, neither at the group level nor at the user level, a default value is returned. The default value is passed to the constructors of this class, either as a value or a PreferencePropertyTDefaultValueCalculatorCallback. If no default value exists, null is returned for reference types, and 0 is returned for value types. Setting the property will only affect the user level value and override the inherited group value (if such exists). After setting or resetting the value of a preference property, Save() must be called on the owning preference to cause the property to be persisted. |
|   | [ValueType](P_Spotfire_Dxp_Framework_Preferences_PreferencePropertyBase_ValueType.md) | Gets the type of the value of this property.(Inherited from[PreferencePropertyBase](T_Spotfire_Dxp_Framework_Preferences_PreferencePropertyBase.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [OnValueChanged](M_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1_OnValueChanged.md) | Use this method to report changes that may have occurred inside of an mutable property value. The Save must be used to persist the changes. |
|   | [Reset](M_Spotfire_Dxp_Framework_Preferences_PreferencePropertyBase_Reset.md) | Resets any value that may explicitly have been given to this property on a user level basis through a call to Value. The effect of resetting a property is that when the Value of it is queried, either the group value or the default value will be returned.(Inherited from[PreferencePropertyBase](T_Spotfire_Dxp_Framework_Preferences_PreferencePropertyBase.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [UndoChanges](M_Spotfire_Dxp_Framework_Preferences_PreferencePropertyBase_UndoChanges.md) | Undoes any changes that may have been to the value of this property since it was last saved.(Inherited from[PreferencePropertyBase](T_Spotfire_Dxp_Framework_Preferences_PreferencePropertyBase.md).) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)[Spotfire.Dxp.Framework.PreferencesPreferenceBase](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md)[Spotfire.Dxp.Framework.PreferencesPreferenceManager](T_Spotfire_Dxp_Framework_Preferences_PreferenceManager.md)