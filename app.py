import streamlit as st
import pandas as pd

# Configure the page with calculator emoji favicon
st.set_page_config(
    page_title="Shift Calculator",
    page_icon="🏪",
    layout="centered",
    initial_sidebar_state="collapsed"
)


def validate_numeric_input(value, field_name):
    """
    Validate that the input is a valid numeric value.
    Returns the numeric value if valid, None if invalid.
    """
    if value == "":
        return None
    try:
        return float(value)
    except ValueError:
        st.error(f"Please enter a valid number for {field_name}")
        return None


def validate_shift_sequence(shift1, shift2, shift3):
    """
    Validate that shift values are in logical sequence (each shift >= previous)
    Returns tuple of (is_valid, error_message)
    """
    if shift1 is None or shift2 is None or shift3 is None:
        return True, None  # Don't validate incomplete sequences
    
    if shift2 < shift1:
        return False, "Shift 2 should be greater than or equal to Shift 1"
    if shift3 < shift2:
        return False, "Shift 3 should be greater than or equal to Shift 2"
    
    return True, None

def calculate_shift_differences(shift1, shift2, shift3):
    """
    Calculate the shift differences: 
    - First: Shift 2 - Shift 1
    - Second: Shift 3 - Shift 1 - (Shift 2 - Shift 1)
    Returns tuple of (shift3_result, shift2_result) or (None, None) if any input is invalid
    """
    if shift1 is None or shift2 is None or shift3 is None:
        return None, None

    # Calculate shift 2 - shift 1
    shift2_result = shift2 - shift1

    # Calculate shift 3 - shift 1 - (shift 2 - shift 1)
    shift3_result = shift3 - shift1 - shift2_result

    return shift3_result, shift2_result


def check_all_values_entered(set1_result, set1_shift2_result, set2_result, set2_shift2_result, set3_result, set3_shift2_result):
    """Check if all calculations are complete"""
    return (set1_result is not None and set1_shift2_result is not None and
            set2_result is not None and set2_shift2_result is not None and
            set3_result is not None and set3_shift2_result is not None)

def show_summary_section(set1_shift1, set1_shift2_result, set1_shift3_result,
                        set2_shift1, set2_shift2_result, set2_shift3_result,
                        set3_shift1, set3_shift2_result, set3_shift3_result):
    """Display the summary section with all final values"""
    st.subheader("📋 Summary of All Final Values")
    
    # Create summary in a more mobile-friendly format
    summary_data = [
        {
            "Category": "Physical Sales",
            "Shift 1": set1_shift1,
            "Shift 2": set1_shift2_result,
            "Shift 3": set1_shift3_result
        },
        {
            "Category": "Physical Cashes",
            "Shift 1": set2_shift1,
            "Shift 2": set2_shift2_result,
            "Shift 3": set2_shift3_result
        },
        {
            "Category": "Scratch Cashes",
            "Shift 1": set3_shift1,
            "Shift 2": set3_shift2_result,
            "Shift 3": set3_shift3_result
        }
    ]
    
    df = pd.DataFrame(summary_data)
    st.dataframe(df, use_container_width=True, hide_index=True)

def render_physical_sales_page():
    """Render the Physical Sales page"""
    st.title("📊 Physical Sales")
    st.write("Step 1 of 3: Enter your Physical Sales shift values")
    
    # Progress indicator
    st.progress(1/3, text="Physical Sales")
    
    # Input fields
    col1, col2, col3 = st.columns(3)
    with col1:
        set1_shift1_input = st.text_input("Shift 1",
                                          key="set1_shift1",
                                          placeholder="Enter number",
                                          help="💡 Enter the first shift value")
        if set1_shift1_input == "":
            st.markdown("🔴 **Field empty**", unsafe_allow_html=True)
    with col2:
        set1_shift2_input = st.text_input("Shift 2",
                                          key="set1_shift2",
                                          placeholder="Enter number",
                                          help="💡 Should be ≥ Shift 1")
        if set1_shift2_input == "":
            st.markdown("🔴 **Field empty**", unsafe_allow_html=True)
    with col3:
        set1_shift3_input = st.text_input("Shift 3",
                                          key="set1_shift3",
                                          placeholder="Enter number",
                                          help="💡 Should be ≥ Shift 2")
        if set1_shift3_input == "":
            st.markdown("🔴 **Field empty**", unsafe_allow_html=True)

    # Validate inputs
    set1_shift1 = validate_numeric_input(set1_shift1_input, "Physical Sales Shift 1")
    set1_shift2 = validate_numeric_input(set1_shift2_input, "Physical Sales Shift 2")
    set1_shift3 = validate_numeric_input(set1_shift3_input, "Physical Sales Shift 3")

    # Validate shift sequence
    sequence_valid, sequence_error = validate_shift_sequence(set1_shift1, set1_shift2, set1_shift3)
    if not sequence_valid:
        st.error(f"⚠️ Physical Sales: {sequence_error}")

    # Calculate differences
    set1_shift3_result, set1_shift2_result = calculate_shift_differences(set1_shift1, set1_shift2, set1_shift3)

    # Results display
    if set1_shift3_result is not None and set1_shift2_result is not None:
        st.success("**Physical Sales Results:**")
        col_r1, col_r2, col_r3 = st.columns(3)
        with col_r1:
            st.metric("Shift 1", set1_shift1)
        with col_r2:
            st.metric("Shift 2", set1_shift2_result)
        with col_r3:
            st.metric("Shift 3", set1_shift3_result)
            
        with st.expander("View Physical Sales Calculations"):
            st.write(f"Shift 2 - Shift 1 = {set1_shift2} - {set1_shift1} = **{set1_shift2_result}**")
            st.write(f"Shift 3 - Shift 1 - ({set1_shift2_result}) = {set1_shift3} - {set1_shift1} - {set1_shift2_result} = **{set1_shift3_result}**")
        
        st.markdown("---")
        if st.button("Next: Physical Cashes →", type="primary", use_container_width=True):
            st.session_state.page = "physical_cashes"
            st.rerun()
    else:
        st.info("Enter all Physical Sales values to continue to next step")

def render_physical_cashes_page():
    """Render the Physical Cashes page"""
    st.title("💰 Physical Cashes")
    st.write("Step 2 of 3: Enter your Physical Cashes shift values")
    
    # Progress indicator
    st.progress(2/3, text="Physical Cashes")
    
    # Input fields
    col1, col2, col3 = st.columns(3)
    with col1:
        set2_shift1_input = st.text_input("Shift 1",
                                          key="set2_shift1",
                                          placeholder="Enter number",
                                          help="💡 Enter the first shift value")
        if set2_shift1_input == "":
            st.markdown("🔴 **Field empty**", unsafe_allow_html=True)
    with col2:
        set2_shift2_input = st.text_input("Shift 2",
                                          key="set2_shift2",
                                          placeholder="Enter number",
                                          help="💡 Should be ≥ Shift 1")
        if set2_shift2_input == "":
            st.markdown("🔴 **Field empty**", unsafe_allow_html=True)
    with col3:
        set2_shift3_input = st.text_input("Shift 3",
                                          key="set2_shift3",
                                          placeholder="Enter number",
                                          help="💡 Should be ≥ Shift 2")
        if set2_shift3_input == "":
            st.markdown("🔴 **Field empty**", unsafe_allow_html=True)

    # Validate inputs
    set2_shift1 = validate_numeric_input(set2_shift1_input, "Physical Cashes Shift 1")
    set2_shift2 = validate_numeric_input(set2_shift2_input, "Physical Cashes Shift 2")
    set2_shift3 = validate_numeric_input(set2_shift3_input, "Physical Cashes Shift 3")

    # Validate shift sequence
    sequence_valid, sequence_error = validate_shift_sequence(set2_shift1, set2_shift2, set2_shift3)
    if not sequence_valid:
        st.error(f"⚠️ Physical Cashes: {sequence_error}")

    # Calculate differences
    set2_shift3_result, set2_shift2_result = calculate_shift_differences(set2_shift1, set2_shift2, set2_shift3)

    # Results display
    if set2_shift3_result is not None and set2_shift2_result is not None:
        st.success("**Physical Cashes Results:**")
        col_r1, col_r2, col_r3 = st.columns(3)
        with col_r1:
            st.metric("Shift 1", set2_shift1)
        with col_r2:
            st.metric("Shift 2", set2_shift2_result)
        with col_r3:
            st.metric("Shift 3", set2_shift3_result)
            
        with st.expander("View Physical Cashes Calculations"):
            st.write(f"Shift 2 - Shift 1 = {set2_shift2} - {set2_shift1} = **{set2_shift2_result}**")
            st.write(f"Shift 3 - Shift 1 - ({set2_shift2_result}) = {set2_shift3} - {set2_shift1} - {set2_shift2_result} = **{set2_shift3_result}**")
        
        st.markdown("---")
        col_nav1, col_nav2 = st.columns(2)
        with col_nav1:
            if st.button("← Back: Physical Sales", type="secondary", use_container_width=True):
                st.session_state.page = "physical_sales"
                st.rerun()
        with col_nav2:
            if st.button("Next: Scratch Cashes →", type="primary", use_container_width=True):
                st.session_state.page = "scratch_cashes"
                st.rerun()
    else:
        st.info("Enter all Physical Cashes values to continue")
        st.markdown("---")
        if st.button("← Back: Physical Sales", type="secondary", use_container_width=True):
            st.session_state.page = "physical_sales"
            st.rerun()

def render_scratch_cashes_page():
    """Render the Scratch Cashes page"""
    st.title("🎫 Scratch Cashes")
    st.write("Step 3 of 3: Enter your Scratch Cashes shift values")
    
    # Progress indicator
    st.progress(3/3, text="Scratch Cashes")
    
    # Input fields
    col1, col2, col3 = st.columns(3)
    with col1:
        set3_shift1_input = st.text_input("Shift 1",
                                          key="set3_shift1",
                                          placeholder="Enter number",
                                          help="💡 Enter the first shift value")
        if set3_shift1_input == "":
            st.markdown("🔴 **Field empty**", unsafe_allow_html=True)
    with col2:
        set3_shift2_input = st.text_input("Shift 2",
                                          key="set3_shift2",
                                          placeholder="Enter number",
                                          help="💡 Should be ≥ Shift 1")
        if set3_shift2_input == "":
            st.markdown("🔴 **Field empty**", unsafe_allow_html=True)
    with col3:
        set3_shift3_input = st.text_input("Shift 3",
                                          key="set3_shift3",
                                          placeholder="Enter number",
                                          help="💡 Should be ≥ Shift 2")
        if set3_shift3_input == "":
            st.markdown("🔴 **Field empty**", unsafe_allow_html=True)

    # Validate inputs
    set3_shift1 = validate_numeric_input(set3_shift1_input, "Scratch Cashes Shift 1")
    set3_shift2 = validate_numeric_input(set3_shift2_input, "Scratch Cashes Shift 2")
    set3_shift3 = validate_numeric_input(set3_shift3_input, "Scratch Cashes Shift 3")

    # Validate shift sequence
    sequence_valid, sequence_error = validate_shift_sequence(set3_shift1, set3_shift2, set3_shift3)
    if not sequence_valid:
        st.error(f"⚠️ Scratch Cashes: {sequence_error}")

    # Calculate differences
    set3_shift3_result, set3_shift2_result = calculate_shift_differences(set3_shift1, set3_shift2, set3_shift3)

    # Results display
    if set3_shift3_result is not None and set3_shift2_result is not None:
        st.success("**Scratch Cashes Results:**")
        col_r1, col_r2, col_r3 = st.columns(3)
        with col_r1:
            st.metric("Shift 1", set3_shift1)
        with col_r2:
            st.metric("Shift 2", set3_shift2_result)
        with col_r3:
            st.metric("Shift 3", set3_shift3_result)
            
        with st.expander("View Scratch Cashes Calculations"):
            st.write(f"Shift 2 - Shift 1 = {set3_shift2} - {set3_shift1} = **{set3_shift2_result}**")
            st.write(f"Shift 3 - Shift 1 - ({set3_shift2_result}) = {set3_shift3} - {set3_shift1} - {set3_shift2_result} = **{set3_shift3_result}**")
        
        # Check if all previous sections are complete for summary
        all_complete = all([
            st.session_state.get("set1_shift1"), st.session_state.get("set1_shift2"), st.session_state.get("set1_shift3"),
            st.session_state.get("set2_shift1"), st.session_state.get("set2_shift2"), st.session_state.get("set2_shift3"),
            set3_shift1_input, set3_shift2_input, set3_shift3_input
        ])
        
        if all_complete:
            st.markdown("---")
            if st.button("📋 View Complete Summary", type="primary", use_container_width=True):
                # Calculate all results for summary
                val1_1 = float(st.session_state.get("set1_shift1", 0))
                val1_2 = float(st.session_state.get("set1_shift2", 0))
                val1_3 = float(st.session_state.get("set1_shift3", 0))
                val2_1 = float(st.session_state.get("set2_shift1", 0))
                val2_2 = float(st.session_state.get("set2_shift2", 0))
                val2_3 = float(st.session_state.get("set2_shift3", 0))
                
                res1_3, res1_2 = calculate_shift_differences(val1_1, val1_2, val1_3)
                res2_3, res2_2 = calculate_shift_differences(val2_1, val2_2, val2_3)
                
                show_summary_section(val1_1, res1_2, res1_3, val2_1, res2_2, res2_3, set3_shift1, set3_shift2_result, set3_shift3_result)
        
        st.markdown("---")
        if st.button("← Back: Physical Cashes", type="secondary", use_container_width=True):
            st.session_state.page = "physical_cashes"
            st.rerun()
    else:
        st.info("Enter all Scratch Cashes values to see results")
        st.markdown("---")
        if st.button("← Back: Physical Cashes", type="secondary", use_container_width=True):
            st.session_state.page = "physical_cashes"
            st.rerun()

def main():
    # Initialize session state for page navigation
    if 'page' not in st.session_state:
        st.session_state.page = "physical_sales"
    
    # Initialize calculations storage
    if 'calculations' not in st.session_state:
        st.session_state.calculations = {}
    
    # Render appropriate page based on session state
    if st.session_state.page == "physical_sales":
        render_physical_sales_page()
    elif st.session_state.page == "physical_cashes":
        render_physical_cashes_page()
    elif st.session_state.page == "scratch_cashes":
        render_scratch_cashes_page()
    
    # Add Clear All button on all pages
    st.markdown("---")
    if st.button("🗑️ Clear All Values & Start Over", type="secondary", use_container_width=True):
        # Clear all input fields and reset to first page
        keys_to_delete = []
        for key in st.session_state.keys():
            if isinstance(key, str) and (key.startswith(('set1_', 'set2_', 'set3_')) or key == 'page'):
                keys_to_delete.append(key)

        for key in keys_to_delete:
            del st.session_state[key]
        
        # Reset to first page
        st.session_state.page = "physical_sales" 
        st.rerun()


if __name__ == "__main__":
    main()

    # Input fields for Physical Sales in columns for better mobile layout
    col1_1, col1_2, col1_3 = st.columns(3)
