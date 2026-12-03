# PreferenceObjectValueChangedEventArgsT Class

| PreferenceObjectValueChangedEventArgsT Class | Spotfire 15.1 API Reference |
| --- | --- |
Event argument used when a preference objects value has changed.
## Inheritance Hierarchy

---
SystemObjectSystemEventArgsSpotfire.Dxp.Framework.PreferencesPreferenceObjectValueChangedEventArgsTNamespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class PreferenceObjectValueChangedEventArgs<T> : EventArgs
```

##### Type Parameters
TThe value type for the preference object.
The PreferenceObjectValueChangedEventArgsT type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Id](P_Spotfire_Dxp_Framework_Preferences_PreferenceObjectValueChangedEventArgs_1_Id.md) | Gets the PreferenceObjectIdentifier of the preference object. |
|   | [NewValue](P_Spotfire_Dxp_Framework_Preferences_PreferenceObjectValueChangedEventArgs_1_NewValue.md) | Gets the new value of the PreferenceObjectT. |
|   | [OldValue](P_Spotfire_Dxp_Framework_Preferences_PreferenceObjectValueChangedEventArgs_1_OldValue.md) | Gets the old value of the PreferenceObjectT. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)[PreferenceObjectTValueChanged](E_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1_ValueChanged.md)