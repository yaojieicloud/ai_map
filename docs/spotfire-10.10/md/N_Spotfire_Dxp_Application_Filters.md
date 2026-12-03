# Spotfire.Dxp.Application.Filters Namespace

| Spotfire.Dxp.Application.Filters Namespace | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
TheSpotfire.Dxp.Application.Filtersnamespace contains classes used to configure filters and filtering schemes in the filter panel.
## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [CheckBoxFilter](T_Spotfire_Dxp_Application_Filters_CheckBoxFilter.md) | Representation of the Check Box Filter. The check box filter allows for one or more values to be selected through a check box control. |
|   | [CheckBoxFilterPropertyNames](T_Spotfire_Dxp_Application_Filters_CheckBoxFilter_PropertyNames.md) | Contains property name constants for the public properties of CheckBoxFilter. |
|   | [CheckBoxHierarchyFilter](T_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter.md) | Representation of the Check Box Hierarchy Filter. |
|   | [CheckBoxHierarchyFilterPropertyNames](T_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_PropertyNames.md) | Contains property name constants for the public properties of CheckBoxHierarchyFilter. |
|   | [ColumnFilter](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md) | This class is an implementation detail and should never be used directly. Instead, always use one of the concrete filter classes: CheckBoxFilter, ItemFilter, RadioButtonFilter, RangeFilter and TextFilter |
|   | [ColumnFilterPropertyNames](T_Spotfire_Dxp_Application_Filters_ColumnFilter_PropertyNames.md) | Contains property name constants for the public properties of ColumnFilter. |
|   | [Filter](T_Spotfire_Dxp_Application_Filters_Filter.md) | The Filter class contains a specific filter implementation. The type of filter is controlled by the property TypeId. |
|   | [FilterPropertyNames](T_Spotfire_Dxp_Application_Filters_Filter_PropertyNames.md) | Contains property name constants for the public properties of Filter. |
|   | [FilterBase](T_Spotfire_Dxp_Application_Filters_FilterBase.md) | This class is an implementation detail and should never be used directly. Instead, always use one of the concrete filter classes: CheckBoxFilter, CheckBoxHierarchyFilter, ItemFilter, RadioButtonFilter, RangeFilter, TextFilter and ListBoxFilter. |
|   | [FilterBasePropertyNames](T_Spotfire_Dxp_Application_Filters_FilterBase_PropertyNames.md) | Contains property name constants for the public properties of Filter. |
|   | [FilterCollection](T_Spotfire_Dxp_Application_Filters_FilterCollection.md) | The FilterCollection contains the Filters for a specific DataTable in a FilteringScheme. |
|   | [FilterCollectionPropertyNames](T_Spotfire_Dxp_Application_Filters_FilterCollection_PropertyNames.md) | Contains property name constants for the public properties of FilterCollection. |
|   | [FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md) | A container for one or more FilterHandles which can be placed into a FilterPanel to group filters. A FilterGroup is uniquely identified by its name within any given panel. |
|   | [FilterGroupPropertyNames](T_Spotfire_Dxp_Application_Filters_FilterGroup_PropertyNames.md) | Contains property name constants for the public properties of FilterGroup. |
|   | [FilterGroupItem](T_Spotfire_Dxp_Application_Filters_FilterGroupItem.md) | Base class for items contained in a FilterGroup. |
|   | [FilterGroupItemPropertyNames](T_Spotfire_Dxp_Application_Filters_FilterGroupItem_PropertyNames.md) | Contains property name constants for the public properties of FilterGroupItem. |
|   | [FilterGroupItemCollection](T_Spotfire_Dxp_Application_Filters_FilterGroupItemCollection.md) | Collection class for FilterGroupItems. |
|   | [FilterGroupItemCollectionPropertyNames](T_Spotfire_Dxp_Application_Filters_FilterGroupItemCollection_PropertyNames.md) | Contains property name constants for the public properties of FilterGroupItemCollection. |
|   | [FilterHandle](T_Spotfire_Dxp_Application_Filters_FilterHandle.md) | A FilterHandle represents a Filter when it is placed inside a FilterGroup. |
|   | [FilterHandlePropertyNames](T_Spotfire_Dxp_Application_Filters_FilterHandle_PropertyNames.md) | Contains property name constants for the public properties of FilterHandle. |
|   | [FilteringScheme](T_Spotfire_Dxp_Application_Filters_FilteringScheme.md) | A FilteringScheme contains Spotfire.Dxp.Application.Filters separated in FilterCollections for each DataTable in the Document. |
|   | [FilteringSchemePropertyNames](T_Spotfire_Dxp_Application_Filters_FilteringScheme_PropertyNames.md) | Contains property name constants for the public properties of FilteringScheme. |
|   | [FilteringSchemeCollection](T_Spotfire_Dxp_Application_Filters_FilteringSchemeCollection.md) | Collection of all FilteringSchemes in this Document. |
|   | [FilteringSchemeCollectionPropertyNames](T_Spotfire_Dxp_Application_Filters_FilteringSchemeCollection_PropertyNames.md) | Contains property name constants for the public properties of FilteringSchemeCollection. |
|   | [FilterPanel](T_Spotfire_Dxp_Application_Filters_FilterPanel.md) | A Filter Panel represents the contents of the TIBCO Spotfire control panel that can contain the data filters. Each Filter Panel contains one or more filter groups in which the filters are placed. These groups and the filters in them are accessible through the TableGroups property. |
|   | [FilterPanelPropertyNames](T_Spotfire_Dxp_Application_Filters_FilterPanel_PropertyNames.md) | Contains property name constants for the public properties of FilterPanel. |
|   | [FilterSubGroup](T_Spotfire_Dxp_Application_Filters_FilterSubGroup.md) | A specialization of the FilterGroup, representing the subgroups within a FilterPanel which can be added to a FilterGroup in TableGroups. New subgroups are created using the AddNewSubGroup(String) method. |
|   | [FilterTypeIdentifiers](T_Spotfire_Dxp_Application_Filters_FilterTypeIdentifiers.md) | Defines the identifiers for built-in filters. |
|   | [HierarchyFilter](T_Spotfire_Dxp_Application_Filters_HierarchyFilter.md) | This class is an implementation detail and should never be used directly. Instead, always use the CheckBoxHierarchyFilter. |
|   | [HierarchyFilterPropertyNames](T_Spotfire_Dxp_Application_Filters_HierarchyFilter_PropertyNames.md) | Contains property name constants for the public properties of HierarchyFilter. |
|   | [ItemFilter](T_Spotfire_Dxp_Application_Filters_ItemFilter.md) | Representation of an ItemFilter. The item filter has the ability to filter on a single value in the column that is applies on. The value that is being filtered on is given by Value. In addition to the distinct values in the DataColumnReference, the Item Filter can filter on the special values given by the ItemFiltering enumeration. The All value is the default value of an Item Filter. The None value is the last value in an Item Filter. The Empty value is only used when the filter column contains empty values. |
|   | [ItemFilterPropertyNames](T_Spotfire_Dxp_Application_Filters_ItemFilter_PropertyNames.md) | Contains property name constants for the public properties of ItemFilter. |
|   | [ListBoxFilter](T_Spotfire_Dxp_Application_Filters_ListBoxFilter.md) | Represents a list box filter. A list box filter allows multiple selection and searching while preserving space. This filter can handle a large amount of categorical values. |
|   | [ListBoxFilterPropertyNames](T_Spotfire_Dxp_Application_Filters_ListBoxFilter_PropertyNames.md) | Contains property name constants for the public properties of ListBoxFilter. |
|   | [RadioButtonFilter](T_Spotfire_Dxp_Application_Filters_RadioButtonFilter.md) | Representation of the Radio Button Filter. Similar to the ItemFilter, this filter can filter on single values in the column that the filter is being applied on. Graphically, the values in the column are represented as radio buttons. |
|   | [RadioButtonFilterPropertyNames](T_Spotfire_Dxp_Application_Filters_RadioButtonFilter_PropertyNames.md) | Contains property name constants for the public properties of RadioButtonFilter. |
|   | [RangeFilter](T_Spotfire_Dxp_Application_Filters_RangeFilter.md) | Representation of a RangeFilter. Range Filters are associated with one data column given by the DataColumnReference property. The ValueRange of the filter, represents the filtering performed by the filter. When the filter is created, this range is set to the extreme (minimum and maximum) values found in the target column. The granularity of filtering in a RangeFilter can be adjusted using the ValueDataRange property. Narrowing this range will cause the filter to "zoom in" and only apply on the values therein. Note that this is graphically visualized in the Filter using three dots. A Range Filter can be applied to a column independent of its value type. Nevertheless, the visual scales supported by the filter are limited by value types. For instance, the Logarithmic scale can only be applied to numeric columns. To query the valid scales on a filter, use the ValidVisualScales property. |
|   | [RangeFilterPropertyNames](T_Spotfire_Dxp_Application_Filters_RangeFilter_PropertyNames.md) | Contains property name constants for the public properties of RangeFilter. |
|   | [SingleValueColumnFilter](T_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter.md) | Base class for column filter that are used to filter on a single value. |
|   | [SingleValueColumnFilterPropertyNames](T_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter_PropertyNames.md) | Contains property name constants for the public properties of SingleValueColumnFilter. |
|   | [TableGroup](T_Spotfire_Dxp_Application_Filters_TableGroup.md) | A specialization of the FilterGroup, representing one root group that exists within a FilterPanel and that can be accessed through the TableGroups property. In addition to the functionality of standard groups, the root group can contain one or more subgroups. Subgroups are added using the AddNewSubGroup(String) method. Additionally, the root filter group is special in the sense that is cannot be renamed. |
|   | [TableGroupPropertyNames](T_Spotfire_Dxp_Application_Filters_TableGroup_PropertyNames.md) | Contains property name constants for the public properties of TableGroup. |
|   | [TableGroupCollection](T_Spotfire_Dxp_Application_Filters_TableGroupCollection.md) | Collection class for TableGroups. |
|   | [TableGroupCollectionPropertyNames](T_Spotfire_Dxp_Application_Filters_TableGroupCollection_PropertyNames.md) | Contains property name constants for the public properties of TableGroupCollection. |
|   | [TextFilter](T_Spotfire_Dxp_Application_Filters_TextFilter.md) | Representation of a TextFilter which uses a search expression to match values from its column. |
|   | [TextFilterPropertyNames](T_Spotfire_Dxp_Application_Filters_TextFilter_PropertyNames.md) | Contains property name constants for the public properties of TextFilter. |

## Structures

---

|   | Structure | Description |
| --- | --- | --- |
|   | [ValueRange](T_Spotfire_Dxp_Application_Filters_ValueRange.md) | A ValueRange represents an interval in a scale containing values of arbitrary types. The range is defined by the properties High and Low. |

## Enumerations

---

|   | Enumeration | Description |
| --- | --- | --- |
|   | [ItemFiltering](T_Spotfire_Dxp_Application_Filters_ItemFiltering.md) | The special values that an ItemFilter or RadioButtonFilter may filter. |
|   | [ValueRangeEndpoint](T_Spotfire_Dxp_Application_Filters_ValueRange_Endpoint.md) | Symbolic values for the end points of a ValueRange. |
|   | [VisualScale](T_Spotfire_Dxp_Application_Filters_VisualScale.md) | Enumeration specifying the valid scale transformations available. |
