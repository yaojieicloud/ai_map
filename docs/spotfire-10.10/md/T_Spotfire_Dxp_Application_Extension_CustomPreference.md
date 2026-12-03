# CustomPreference Class

| CustomPreference Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Extend this class to implement a set of preferences that are

             persisted locally and on the TIBCO Spotfire Analytics server.
## Inheritance Hierarchy

---
SystemObjectDedicatedThreadAccessible[Spotfire.Dxp.Framework.PreferencesPreferenceBase](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md)Spotfire.Dxp.Application.ExtensionCustomPreferenceNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class CustomPreference : PreferenceBase
```

The CustomPreference type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomPreference](M_Spotfire_Dxp_Application_Extension_CustomPreference__ctor.md) | Initializes a new instance of the CustomPreference class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [IsEmpty](P_Spotfire_Dxp_Framework_Preferences_PreferenceBase_IsEmpty.md) | Gets a value indicating whether this preference object only contains default property values or not.(Inherited from[PreferenceBase](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddPreferenceT](M_Spotfire_Dxp_Framework_Preferences_PreferenceBase_AddPreference__1.md) | Call this method (in the constructor of your concrete preference class implementation) to add a new property to your preference class.(Inherited from[PreferenceBase](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md).) |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [OnPropertyChanged](M_Spotfire_Dxp_Framework_Preferences_PreferenceBase_OnPropertyChanged.md) | Override this method to perform desired operations when a the value of a property has changed.(Inherited from[PreferenceBase](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md).) |
|   | [Reset](M_Spotfire_Dxp_Framework_Preferences_PreferenceBase_Reset.md) | Resets all values that may explicitly have been given to the properties of this preference on a user level basis through a calls to Value. The effect of resetting a property is that when the Value of it is queried, either the group value or the default value will be returned.(Inherited from[PreferenceBase](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md).) |
|   | [Save](M_Spotfire_Dxp_Framework_Preferences_PreferenceBase_Save.md) | Persists all changes to the properties of this preference object.(Inherited from[PreferenceBase](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [UndoChanges](M_Spotfire_Dxp_Framework_Preferences_PreferenceBase_UndoChanges.md) | Undoes any changes that may have been to all of the properties of this preference, since it was last saved.(Inherited from[PreferenceBase](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md).) |
Top
## Events

---

|   | Name | Description |
| --- | --- | --- |
|   | [PropertyChanged](E_Spotfire_Dxp_Framework_Preferences_PreferenceBase_PropertyChanged.md) | Occurs when one of the properties in this preference is changed.(Inherited from[PreferenceBase](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md).) |
Top
## Remarks

---
Preferences are used by add-ins to persist one or more values, for example 

             last used settings, user preferred values, etc. An object

             of this type can contain one or more such values, referred to as[Preference Properties](T_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1.md). Thus to

             create a set of preference properties, extend this class and populate

             that class with the properties that shall be persisted.
When a user is logged on, the preference is populated with its persisted values, if such exist. If not, the preference is given default values while waiting for the user to set its values. When preferences are saved, their values are persisted using .Net serialization on the client and on the server depending on the settings of the preference.

Preferences properties can be applied to single users or to user groups. Preferences applied to a group are inherited by all members of the group. The users can, however, choose to override the properties with custom values. In the same way, a group can override the properties inherited from its parent groups. If the group has more than one parent group, the value from the Primary parent group (as defined using the TIBCO Spotfire Administration Manager).

It is important for your preference implementation class to be decorated with the PersistenceVersionAttribute. If it is not, it will not be possible to register the preference class with the preference framework.

## Examples

---
The following example shows an implementation of a preference class

             that stores two preferences of typesstringandArrayListof integers.C#
```csharp
[Spotfire.Dxp.Framework.Persistence.PersistenceVersion(1, 0)] public class MyPreference : CustomPreference { private PreferenceProperty<string> myString; // Defaults to null private PreferenceProperty<ArrayList> numberList; public override string Category { get { return "MyCategory"; } } public override string SubCategory { get { return "MySubCategory"; } } public void AddToList(int value) { this.numberList.Value.Add(value); // Notify the framework of changes this.numberList.OnValueChanged(); } public string MyString { get { return this.myString.Value; } set { // The framwork is aware of the change to the property since // it is explicitly set. this.myString.Value = value; } } public MyPreference() { this.myString = this.AddPreference<string>( new PreferenceProperty<string>( "myString", "1.0", PreferencePersistenceScope.Server, PreferenceUsage.SingleUser)); this.numberList = this.AddPreference<ArrayList>( new PreferenceProperty<ArrayList>( "numberList", "1.0", PreferencePersistenceScope.Server, PreferenceUsage.SingleUser, delegate { // Calculate the default value ArrayList defaultList = new ArrayList(); defaultList.Add(10); return defaultList; })); } }
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)[Spotfire.Dxp.Framework.PreferencesPreferencePropertyT](T_Spotfire_Dxp_Framework_Preferences_PreferenceProperty_1.md)