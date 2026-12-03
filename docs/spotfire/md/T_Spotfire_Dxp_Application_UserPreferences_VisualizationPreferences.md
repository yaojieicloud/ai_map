# VisualizationPreferences Class

| VisualizationPreferences Class | Spotfire 15.1 API Reference |
| --- | --- |
General user preferences for visualizations.
## Inheritance Hierarchy

---
SystemObjectDedicatedThreadAccessible[Spotfire.Dxp.Framework.PreferencesPreferenceBase](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md)Spotfire.Dxp.Application.UserPreferencesVisualizationPreferencesNamespace:[Spotfire.Dxp.Application.UserPreferences](N_Spotfire_Dxp_Application_UserPreferences.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[PersistenceVersionAttribute(14, 0)] public sealed class VisualizationPreferences : PreferenceBase
```

The VisualizationPreferences type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AxisTitleFont](P_Spotfire_Dxp_Application_UserPreferences_VisualizationPreferences_AxisTitleFont.md) | Obsolete.Gets the axis title font. |
|   | [AxisTitleFontMetadata](P_Spotfire_Dxp_Application_UserPreferences_VisualizationPreferences_AxisTitleFontMetadata.md) | Gets the metadata for the axis title font. |
|   | [Category](P_Spotfire_Dxp_Application_UserPreferences_VisualizationPreferences_Category.md) | Category for the preference.(OverridesPreferenceBase.Category.) |
|   | [IsEmpty](P_Spotfire_Dxp_Framework_Preferences_PreferenceBase_IsEmpty.md) | Gets a value indicating whether this preference object only contains default property values or not.(Inherited from[PreferenceBase](T_Spotfire_Dxp_Framework_Preferences_PreferenceBase.md).) |
|   | [LegendFont](P_Spotfire_Dxp_Application_UserPreferences_VisualizationPreferences_LegendFont.md) | Obsolete.Gets the legend font. |
|   | [LegendFontMetadata](P_Spotfire_Dxp_Application_UserPreferences_VisualizationPreferences_LegendFontMetadata.md) | Gets the metadata for the legend font. |
|   | [LimitingMarkingsEmptyBehavior](P_Spotfire_Dxp_Application_UserPreferences_VisualizationPreferences_LimitingMarkingsEmptyBehavior.md) | Gets or sets the default behavior for when the limiting markings are empty. |
|   | [LimitingMarkingsEmptyMessage](P_Spotfire_Dxp_Application_UserPreferences_VisualizationPreferences_LimitingMarkingsEmptyMessage.md) | Gets or sets the default message to show when the limiting markings are empty. This message is used when LimitingMarkingsEmptyBehavior is set to ShowMessage. |
|   | [LinesAndCurvesFont](P_Spotfire_Dxp_Application_UserPreferences_VisualizationPreferences_LinesAndCurvesFont.md) | Obsolete.Gets the Lines and Curves font. |
|   | [LinesAndCurvesFontMetadata](P_Spotfire_Dxp_Application_UserPreferences_VisualizationPreferences_LinesAndCurvesFontMetadata.md) | Gets the metadata for the Lines and Curves font. |
|   | [OtherLabelFont](P_Spotfire_Dxp_Application_UserPreferences_VisualizationPreferences_OtherLabelFont.md) | Obsolete.Gets the other labels font. |
|   | [OtherLabelFontMetadata](P_Spotfire_Dxp_Application_UserPreferences_VisualizationPreferences_OtherLabelFontMetadata.md) | Gets the metadata for the other labels font. |
|   | [PreferredAggregationMethodForNumericColumns](P_Spotfire_Dxp_Application_UserPreferences_VisualizationPreferences_PreferredAggregationMethodForNumericColumns.md) | Gets or sets the preferred aggregation method for numeric columns. When a visualization is configured by heuristics, this method will be used to aggregate numeric columns unless overridden by other settings, such as PreferredAggregationMethod. |
|   | [ScaleLabelFont](P_Spotfire_Dxp_Application_UserPreferences_VisualizationPreferences_ScaleLabelFont.md) | Obsolete.Gets the scale label font. |
|   | [ScaleLabelFontMetadata](P_Spotfire_Dxp_Application_UserPreferences_VisualizationPreferences_ScaleLabelFontMetadata.md) | Gets the metadata for the scale label font. |
|   | [SubCategory](P_Spotfire_Dxp_Application_UserPreferences_VisualizationPreferences_SubCategory.md) | Sub category for the preference.(OverridesPreferenceBase.SubCategory.) |
|   | [TrellisLabelFont](P_Spotfire_Dxp_Application_UserPreferences_VisualizationPreferences_TrellisLabelFont.md) | Obsolete.Gets the trellis label font. |
|   | [TrellisLabelFontMetadata](P_Spotfire_Dxp_Application_UserPreferences_VisualizationPreferences_TrellisLabelFontMetadata.md) | Gets the metadata for the trellis label font. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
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
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.UserPreferences Namespace](N_Spotfire_Dxp_Application_UserPreferences.md)